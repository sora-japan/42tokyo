*This project has been created as part of the 42 curriculum by tfujikaw.*

# Born2beRoot

## Description

VirtualBox 上に Debian の仮想マシン(VM)を作り、GUI を持たない最小構成のサーバーを、決められたセキュリティルールに沿って構築するプロジェクトです。仮想化、ディスクの暗号化と LVM、ユーザー管理、sudo、ファイアウォール、SSH、定期実行の基礎を身につけることを目的としています。

| 項目 | 内容 |
|---|---|
| OS | Debian 13(安定版、GUI なし) |
| VM | VirtualBox、2 vCPU、メモリ 2048MB、ディスク 12GB(VDI) |
| ホスト名 / ユーザー | `tfujikaw42` / `tfujikaw`(`sudo`、`user42` グループ) |
| ディスク | LUKS で暗号化した領域の上に LVM(root、swap、home) |
| 公開ポート | 4242(SSH)のみ |
| 強制アクセス制御 | AppArmor(起動時から有効) |
| 監視 | `monitoring.sh` を起動時と 10 分ごとに実行 |

### リポジトリの内容

- `README.md`:このファイル
- `signature.txt`:VM の仮想ディスク(`.vdi`)の SHA-1

VM 本体はリポジトリに含めていません。

## Instructions

### 1. 署名を確認する(VM を起動する前)

VM を起動するとディスクに書き込みが起き、署名が変わります。必ず停止した状態で確認します。

```bash
sha1sum <path>/Born2beroot.vdi | awk '{print $1}' | diff - signature.txt
VBoxManage snapshot Born2beroot list
```

`diff` が何も出力しなければ一致しています。元の状態を保つため、起動前に `.vdi` を複製しておき、使い終わったら VM を停止して複製から戻します。スナップショットを使う場合は、削除するだけだと変更が元のディスクに統合されるため、先に復元してから削除し、署名を確認し直します。

### 2. 起動してログインする

1. VM を起動し、ディスクの暗号化パスフレーズを入力する
2. ログイン画面で一般ユーザーとしてログインする
3. またはホストから SSH で接続する

```bash
ssh tfujikaw@127.0.0.1 -p 4242
```

VirtualBox の NAT では外から VM に直接届かないため、ホストの 4242 番を VM の 4242 番へポートフォワーディングしています。

### 3. 状態を確認する

| 確認したいこと | コマンド |
|---|---|
| OS | `head -n 2 /etc/os-release` |
| GUI がない | `dpkg -l \| grep -E 'xserver-xorg\|xwayland\|gdm3\|lightdm\|sddm'`(何も出なければ GUI なし) |
| パーティション | `lsblk` |
| ホスト名 | `hostname` |
| 所属グループ | `id tfujikaw`、`getent group sudo user42` |
| AppArmor | `sudo aa-status` |
| UFW | `sudo systemctl status ufw`、`sudo ufw status verbose` |
| SSH | `sudo systemctl status ssh`、`sudo ss -tunlp` |
| パスワードの期限 | `sudo chage -l <user>` |
| sudo | `dpkg -l sudo`、`sudo ls -l /var/log/sudo/` |
| cron | `systemctl status cron`、`sudo crontab -l` |

## Project description

### 仮想マシンの仕組みと目的

VM は、ソフトウェアで再現した 1 台のコンピューターです。**ハイパーバイザー**が物理マシンの CPU、メモリ、ディスク、ネットワークを分割し、仮想のハードウェアとして VM に渡します。VM の中の OS(ゲスト)は、専用のマシンで動いているかのように動作します。

- **Type 1**:ハードウェア上で直接動く(VMware ESXi など)
- **Type 2**:普通の OS の上でアプリとして動く(**VirtualBox はこちら**)

多くのゲスト命令は、CPU の仮想化支援機能(Intel VT-x / AMD-V)によって物理 CPU で直接実行されるため、高速に動きます。仮想ディスクの実体は、ホスト上の 1 つのファイル(`.vdi`)です。

VM を使う目的は次のとおりです。

- **隔離**:VM を壊したり侵入されたりしても、ホストに影響しにくい
- **資源の有効活用**:1 台の物理マシンで複数のサーバーを動かせる
- **再現性**:複製や復元が簡単で、検証や学習に向く
- **複数 OS の利用**:ホストと違う OS を試せる

### OS の選択:Debian

初めてのサーバー構築なので、安定していて資料が多く、最小構成にしやすい Debian を選びました。

| | Debian | Rocky Linux |
|---|---|---|
| 長所 | 安定版のパッケージは十分に検証されている。公式文書と情報が豊富。パッケージ数が多い。AppArmor が標準で有効。コミュニティ主導で無料 | RHEL 互換で、企業のサーバーと同じ環境を無料で使える。サポート期間が約 10 年と長い。SELinux と firewalld が標準で有効で、細かく制御できる |
| 短所 | 安定性を優先するため、ソフトのバージョンが古めになる。サポート期間は Rocky より短い。公式の商用サポートがない | SELinux などの設定が複雑で、初心者には難しい。標準リポジトリのパッケージ数が少なく、EPEL などの追加が必要になることがある。ソフトのバージョンが古めになる |

Rocky は、RHEL 互換や長期サポートが必要な企業環境に向いています。今回は小規模な学習用サーバーなので、その利点よりも、Debian の構築しやすさと情報の多さを優先しました。

#### apt と aptitude

どちらも `.deb` パッケージを管理するツールで、実際のインストールは下位の `dpkg` が行います。

| | apt | aptitude |
|---|---|---|
| 操作 | コマンドライン | コマンドラインと対話型のテキスト画面 |
| 導入 | 標準で入っている | 別途インストールが必要 |
| 依存関係の衝突 | 基本的に 1 つの解決案を示す | 複数の解決案を示し、選べる |
| 不要パッケージ | `apt autoremove` で削除 | 自動で入り不要になったものを、操作時に削除する |

日常の操作には `apt` で十分なので、このプロジェクトでは `apt` を使っています。

#### AppArmor

**プログラムごとに**、触れてよいファイルや権限を制限するカーネルの仕組み(強制アクセス制御、MAC)です。通常の権限(`rwx`)が「誰が」を制限するのに対し、AppArmor は「どのプログラムが」を制限します。プログラムが乗っ取られても、プロファイルで許可された範囲しか触れないため、被害を抑えられます。

- `enforce`:違反を拒否して記録する
- `complain`:違反を許可し、記録だけする

### 主な設計

#### パーティション

```
sda
├─sda1                /boot   暗号化なし
├─sda2                        拡張パーティション(入れ物)
└─sda5
  └─sda5_crypt                LUKS による暗号化
    ├─root            /
    ├─swap            [SWAP]
    └─home            /home
```

- **暗号化(LUKS)**:ディスクやファイルを盗まれても、パスフレーズなしでは中身を読めません。LVM 全体を暗号化しているので、swap に書き出されたメモリの内容も保護されます。
- **`/boot` は暗号化しない**:暗号化を解除する前に、カーネルと initramfs を読み込む必要があるためです。
- **`/home` を分離**:ユーザーのファイルが増えても `/` を圧迫せず、システムが止まりにくくなります。

**LVM(Logical Volume Manager)** は、物理ディスクとファイルシステムの間に入り、容量を柔軟に管理する仕組みです。

```
PV(物理ボリューム) → VG(ボリュームグループ) → LV(論理ボリューム)
 ディスクや領域          容量をまとめたプール         切り出して使う領域
```

普通のパーティションはサイズ変更が難しく、連続した領域が必要です。LVM なら後から LV を広げたり、ディスクを追加して VG の容量を増やしたりできます。反面、層が増えるぶん構成と障害対応は複雑になります。確認には `sudo pvs`、`sudo vgs`、`sudo lvs` を使います。

#### パスワードポリシー

| ルール | 設定 | ファイル |
|---|---|---|
| 30 日で期限切れ | `PASS_MAX_DAYS 30` | `/etc/login.defs` |
| 変更は最低 2 日空ける | `PASS_MIN_DAYS 2` | 同上 |
| 期限の 7 日前に警告 | `PASS_WARN_AGE 7` | 同上 |
| 10 文字以上 | `minlen = 10` | `/etc/security/pwquality.conf` |
| 大文字、小文字、数字を各 1 つ以上 | `ucredit = -1`、`lcredit = -1`、`dcredit = -1` | 同上 |
| 同じ文字の連続は 3 つまで | `maxrepeat = 3` | 同上 |
| ユーザー名を含めない | `usercheck = 1` | 同上 |
| 前回にない文字を 7 つ以上 | `difok = 7` | 同上 |
| root にも適用 | `enforce_for_root` | 同上 |

- `-1` は「その種類の文字が最低 1 つ必要」という意味です。
- `login.defs` は**これから作るユーザー**にだけ効きます。既存の root と `tfujikaw` には `chage -M 30 -m 2 -W 7 <user>` で設定しました。
- `pwquality.conf` は、パスワード変更時に PAM のモジュール `pam_pwquality` が読み込みます。
- root が変更するときは旧パスワードを入力しないので比較ができず、`difok` は適用されません。

| 利点 | 欠点 |
|---|---|
| 長さと文字種により、総当たりや辞書攻撃に強くなる | 覚えにくく、メモや使い回しを招くことがある |
| 期限により、漏れたパスワードを使える期間が短くなる | 定期変更で `Pass1` → `Pass2` のような安易な変更が起きやすい |
| 最低 2 日の間隔により、連続で変更して元に戻すことを防ぐ | 漏えいに気づいても、本人は 2 日間変更できないことがある(root が対応) |

#### sudo

`sudo` は、許可されたユーザーが一部のコマンドだけを root 権限で実行するための仕組みです。root のパスワードを共有せずに済み、誰が何をしたかが記録され、常に root で作業するより誤操作の危険が減ります。

例:一般ユーザーが `apt update` を実行すると権限不足で失敗しますが、`sudo apt update` なら**自分の**パスワードで実行でき、記録も残ります。

設定は `/etc/sudoers.d/sudo_config` にあります。構文ミスで sudo が使えなくなるのを防ぐため、必ず `visudo -f` で編集します。

| 設定 | 意味 |
|---|---|
| `passwd_tries=3` | パスワードの試行は 3 回まで |
| `badpass_message="..."` | 間違えたときの独自メッセージ |
| `logfile="/var/log/sudo/sudo.log"` | 実行したコマンドの記録 |
| `log_input,log_output` | 入力と出力の記録 |
| `iolog_dir="/var/log/sudo"` | 入出力の記録の保存先 |
| `requiretty` | 端末(TTY)からの実行だけを許可し、不正なプログラムなどが裏で使うのを防ぐ |
| `secure_path="..."` | 検索するパスを固定し、偽のコマンドが実行されるのを防ぐ |

```bash
sudo tail /var/log/sudo/sudo.log       # コマンドの履歴
sudo sudoreplay -d /var/log/sudo -l    # 入出力の記録の一覧
```

#### ユーザー管理

- 普段の作業は `tfujikaw` で行い、必要なときだけ `sudo` を使います。
- グループを使うと、複数のユーザーにまとめて権限を付けられます。`sudo` グループのメンバーは sudo を使えます。

#### サービス

攻撃の対象を減らすため、必要なものだけを入れています。

- **SSH**:ネットワーク越しにサーバーを安全に操作するためのプロトコルです。通信が暗号化されるので、盗聴されても内容を読まれません。認証にはパスワードか公開鍵を使えます。`/etc/ssh/sshd_config` で次のように設定しました。
  - `Port 4242`:標準の 22 番を狙う自動攻撃を減らす(これだけで安全になるわけではない)
  - `PermitRootLogin no`:ユーザー名が知られている root への直接攻撃を防ぎ、誰が操作したかを追えるようにする
- **UFW**:通信をポートなどの条件で許可または拒否する、ファイアウォールの管理ツールです。カーネルの機能(netfilter)を簡単なコマンドで設定できます。受信は原則拒否し、4242 番だけを許可しています。
- **cron**:決めた時刻にコマンドを自動実行します。

### 比較

#### Debian vs Rocky Linux

| | Debian | Rocky Linux |
|---|---|---|
| 系統 | 独立系。Ubuntu などの元 | RHEL 互換 |
| パッケージ | `.deb`、`apt` / `dpkg` | `.rpm`、`dnf` / `rpm` |
| 強制アクセス制御 | AppArmor | SELinux |
| ファイアウォール | UFW(追加して使用) | firewalld(標準) |
| サポート期間 | LTS を含めて約 5 年 | 約 10 年 |
| 向いている用途 | 汎用サーバー、学習 | RHEL 互換が必要な企業環境 |

#### AppArmor vs SELinux

| | AppArmor | SELinux |
|---|---|---|
| 制御の基準 | ファイルの**パス** | ファイルやプロセスに付けた**ラベル** |
| 設定 | プログラムごとのプロファイル。比較的読みやすい | システム全体のポリシー。細かいが複雑 |
| 対象外のプログラム | プロファイルがなければ制限しない | 標準の targeted ポリシーでは主にサービスを制限する |
| 主な採用先 | Debian、Ubuntu、SUSE 系 | RHEL、Rocky、Fedora |

#### UFW vs firewalld

| | UFW | firewalld |
|---|---|---|
| 考え方 | ポートやサービスごとの単純なルール | 信頼度別の**ゾーン**にルールを割り当てる |
| 設定の反映 | すぐに反映され、保存もされる | 一時設定と永続設定(`--permanent`)を分ける |
| 向いている用途 | 単体のサーバー | 複数のネットワークを持つ環境 |
| 例 | `ufw allow 4242` | `firewall-cmd --permanent --add-port=4242/tcp` |

#### VirtualBox vs UTM

| | VirtualBox | UTM |
|---|---|---|
| ホスト OS | Windows、Linux、macOS など | macOS、iOS |
| 仕組み | 独自のハイパーバイザー | QEMU と Apple の仮想化機能 |
| 得意な環境 | x86_64 の PC | Apple Silicon の Mac。別 CPU のエミュレーションも可能(低速) |
| ディスク形式 | 主に `.vdi` | 主に `.qcow2` |

使用した PC が x86_64 の Linux なので、VirtualBox を選びました。

## monitoring.sh

`/usr/local/bin/monitoring.sh` に置いた Bash スクリプトです。情報を変数に集め、最後に `wall` でログイン中の端末へ表示します。Debian 13 の `wall` は SSH の端末に届かないことがあるため、`who` で調べた SSH の端末(`/dev/pts/*`)には直接書き込みます。値は実行のたびに取得するので、常に現在の状態を示します。

| 表示 | 取得方法 | 仕組み |
|---|---|---|
| Architecture | `uname -a` | カーネル名、バージョン、アーキテクチャを表示 |
| Physical CPU | `lscpu -p=SOCKET` | `#` の行を除き、`sort -u` で重複を消して CPU ソケットを数える |
| vCPU | `nproc --all` | 仮想プロセッサの数 |
| Memory Usage | `free -m` | `Mem:` の行から使用量 `$3` と合計 `$2` を取り、`$3 / $2 * 100` で使用率を計算 |
| Disk Usage | `df -BM --total` | メモリ上の `tmpfs` などを除いた `total` 行を、1024 で割って GB にする |
| CPU load | `vmstat 1 2` | 2 回測り、1 秒間の結果である最終行を使う。100 からアイドル率 `$15` を引く |
| Last boot | `uptime -s` | 起動日時。`cut` で分まで表示 |
| LVM use | `lsblk -o TYPE` | `lvm` があれば `yes`、なければ `no` |
| TCP Connections | `ss -Htn state established` | 確立済みの TCP 接続の行数 |
| User log | `who` | ログイン中のユーザー名を取り、重複を除いて数える |
| Network | `hostname -I`、`ip link` | 最初の IP アドレスと MAC アドレス |
| Sudo | `grep -c 'COMMAND='` | `/var/log/sudo/sudo.log` に記録されたコマンドの数 |

- `LC_ALL=C`:言語設定で出力の形式が変わり、`awk` や `grep` が失敗するのを防ぎます。
- `PATH=...`:cron は最小限の `PATH` で動くため、必要な場所を明示しています。
- `${cmds:-0}`:ログがまだないときに `0` を表示します。

### cron による定期実行

root の crontab(`sudo crontab -e`)に登録しています。

```
@reboot sleep 60 && /usr/local/bin/monitoring.sh
*/10 * * * * /usr/local/bin/monitoring.sh
```

```
*/10 * * * *  コマンド
 │   │ │ │ └ 曜日
 │   │ │ └── 月
 │   │ └──── 日
 │   └────── 時
 └────────── 分(*/10 = 10 分ごと、* = 毎分)
```

- **`@reboot`**:起動時に 1 回実行します。表示はログイン中の端末にしか届かないため、`sleep 60` でログインを待ちます。
- **`*/10`**:起動からの経過時間ではなく、時計の 0、10、20…分に実行されます。起動時の表示は `@reboot` が担当します。起動時刻を基準に 10 分間隔にしたい場合は、systemd timer の `OnBootSec` と `OnUnitActiveSec` を使う方法があります。

**間隔を変える**:`sudo crontab -e` で分の欄を変えます。`*/10` を `*` にすると毎分になります。

**スクリプトを変更せずに止める**:スクリプトは呼び出されるだけなので、呼び出す側の cron を止めます。

```bash
sudo systemctl disable --now cron    # 今すぐ止め、次の起動時も動かさない
sudo systemctl enable --now cron     # 元に戻す
ls -l /usr/local/bin/monitoring.sh   # スクリプト自体は残っている
```

cron の他のジョブを残したい場合は、crontab の該当行の先頭に `#` を付けます。

## 運用手順

### ユーザーとグループ

```bash
sudo adduser <user>                # 作成(パスワードはポリシーに従う)
sudo chage -l <user>               # 期限の設定を確認
sudo groupadd <group>              # グループを作成
sudo usermod -aG <group> <user>    # グループに追加
sudo usermod -aG sudo <user>       # sudo を許可
id <user>                          # 確認
```

`-a` を忘れて `-G` だけにすると、指定しなかった追加グループから外れるので注意します。グループの変更は、次のログインから有効になります。

### ホスト名の変更

```bash
sudo hostnamectl set-hostname <new-hostname>
sudo nano /etc/hosts               # 127.0.1.1 の行も同じ名前にする
sudo reboot
hostnamectl                        # 再起動後に確認
```

`/etc/hosts` を直さないと、`sudo` の実行時に「unable to resolve host」と警告が出ます。元に戻すときも同じ手順です。

### ファイアウォールのルール

```bash
sudo ufw allow <port>              # 追加
sudo ufw status numbered           # 番号付きで一覧
sudo ufw delete allow <port>       # 削除(IPv4 と IPv6 の両方)
```

### SSH

```bash
ssh <user>@127.0.0.1 -p 4242       # 一般ユーザー:接続できる
ssh root@127.0.0.1 -p 4242         # root:正しいパスワードでも拒否される
sudo sshd -t                       # 設定の構文を確認
sudo systemctl restart ssh         # 設定を反映
```

## Resources

### 参考資料

- [Debian](https://www.debian.org/)
- [sudo](https://linuc.org/study/column/4047/)
- [ssh] (https://popinsight.jp/blog/?p=50500)

### AI の使用

AI アシスタント(Claude)を、要件の整理、トラブルの原因調査、README の作成に使いました。
