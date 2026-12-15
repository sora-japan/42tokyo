# Born2beRoot 学習ノート

README は「調べるための資料」、このノートは「自分の言葉で話せるようになるための練習帳」です。

**使い方**:質問を見たら、答えを読む前に声に出して説明します。詰まったところだけ答えを読み、翌日にもう一度試します。

## 進め方の目安

1. 全体像(1 章)を、何も見ずに紙に描けるようにする
2. `monitoring.sh`(3 章)を 1 行ずつ説明できるようにする
3. 操作(4 章)を VM で実際に手を動かして練習する
4. 質問集(2 章)と小さな変更(5 章)で仕上げる

---

## 1. 全体像

### 起動してから表示が出るまで

```
電源オン
 → BIOS が GRUB を起動
 → GRUB が /boot からカーネルと initramfs を読む   ← /boot は暗号化していないので読める
 → パスフレーズを入力し、LUKS を解除               ← ここで初めて中身が読める
 → LVM の root、swap、home が使えるようになる
 → systemd が各サービスを起動(AppArmor、UFW、SSH、cron)
 → cron が @reboot を実行 → 60 秒待つ → monitoring.sh
```

### SSH の通信が届くまで

```
学校の PC:127.0.0.1:4242
 → VirtualBox のポートフォワーディング
 → VM:4242 → UFW(4242 は許可) → sshd(root は拒否) → ログイン
```

### どのファイルが何を決めるか

| ファイル | 決めること |
|---|---|
| `/etc/ssh/sshd_config` | SSH のポート、root ログインの可否 |
| `/etc/login.defs` | **これから作る**ユーザーのパスワードの期限 |
| `/etc/security/pwquality.conf` | パスワードの強度 |
| `/etc/pam.d/common-password` | パスワード変更時に強度チェックを呼び出す |
| `/etc/sudoers.d/sudo_config` | sudo のルール |
| root の crontab | `monitoring.sh` をいつ実行するか |
| `/etc/hosts` | ホスト名と IP アドレスの対応 |

---

## 2. 質問集

### 仮想マシンと OS

**Q. 仮想マシンとは?**
ソフトウェアで再現したコンピューターです。ハイパーバイザー(今回は VirtualBox)が、物理マシンの CPU、メモリ、ディスクを分けて渡します。

**Q. 何が便利?**
ホストから隔離できる、1 台で複数のサーバーを動かせる、複製や復元が簡単、の 3 つです。

**Q. なぜ Debian?**
初めてのサーバー構築なので、情報が多く構築しやすいほうを選びました。Rocky は RHEL 互換で約 10 年サポートされる長所がありますが、SELinux などの設定が複雑です。

**Q. apt と aptitude の違いは?**
どちらもパッケージ管理ツールです。aptitude には対話型の画面があり、依存関係が衝突したときに複数の解決案を出します。apt は標準で入っていて、日常の操作には十分です。

**Q. AppArmor とは?**
プログラムごとに、触れてよいファイルや権限を制限する仕組みです。`rwx` は「誰が」、AppArmor は「どのプログラムが」を制限します。SELinux は同じ目的ですが、パスではなくラベルで判断します。

### ディスク

**Q. LVM とは?**
ディスクとファイルシステムの間に入り、容量を柔軟に扱う仕組みです。PV(材料)を VG(プール)にまとめ、LV(使う領域)を切り出します。後からサイズを変えやすいのが利点です。

**Q. LUKS と LVM の違いは?**
LUKS は**暗号化**、LVM は**容量の管理**です。今回は LUKS で暗号化した領域の上に LVM を置いたので、root、swap、home のすべてが暗号化されています。

**Q. なぜ `/boot` は暗号化しない?**
暗号化を解除するためのプログラム自体を、先に読み込む必要があるからです。

### パスワード

**Q. どうやって設定した?**
期限は `/etc/login.defs`、強度は `/etc/security/pwquality.conf` です。`login.defs` は既存のユーザーに効かないので、root と `tfujikaw` には `chage` で設定しました。

**Q. 設定した後に、なぜ全員のパスワードを変えた?**
強度のチェックは変更時にだけ行われ、すでにあるパスワードは調べられないからです。

**Q. このポリシーの長所と短所は?**
長所は、推測や総当たりに強くなり、漏れても使える期間が限られることです。短所は、覚えにくくメモや使い回しを招くことと、定期変更で末尾の数字だけ変えるような安易な変更が起きやすいことです。

**Q. `difok` はなぜ root に効かない?**
root は変更時に古いパスワードを入力しないので、比べる相手がないからです。

### sudo

**Q. sudo とは? root で作業するのと何が違う?**
許可されたユーザーが、必要なコマンドだけを root 権限で実行する仕組みです。root のパスワードを共有せずに済み、記録が残り、誤操作も減ります。

**Q. `sudo` と `su -` の違いは?**
`sudo` は**自分の**パスワードで 1 つのコマンドを実行します。`su -` は **root の**パスワードで root に切り替わります。

**Q. `requiretty` と `secure_path` は何のため?**
`requiretty` は、端末のない裏のプログラムから sudo を使われるのを防ぎます。`secure_path` は、探す場所を固定し、偽のコマンドが実行されるのを防ぎます。

**Q. なぜ `visudo` で編集する?**
保存前に構文を確認してくれるからです。間違えたまま保存すると、sudo が使えなくなることがあります。

**Q. `sudo cat >> ファイル` が失敗するのはなぜ?**
sudo が効くのは `cat` だけで、`>>` の書き込みは一般ユーザーの権限で行われるからです。`sudo tee -a ファイル` を使います。

### ネットワーク

**Q. SSH とは?**
離れたコンピューターを、暗号化された通信で操作する仕組みです。

**Q. なぜ root の SSH ログインを禁止する?**
`root` という名前は誰でも知っていて狙われやすく、誰が操作したのかも分からなくなるからです。

**Q. UFW とは?**
どのポートへの通信を通すかを決める、ファイアウォールの管理ツールです。受信は原則拒否し、4242 番だけを許可しています。

**Q. sshd のポートを変えるだけではだめ?**
UFW でも許可しないと通信が届きません。VirtualBox のポートフォワーディングも必要です。この 3 つがそろって初めて接続できます。

### cron

**Q. cron とは?**
決めた時刻にコマンドを自動で実行する仕組みです。

**Q. `*/10` は起動から 10 分ごと?**
いいえ。時計の 0、10、20…分に実行されます。起動時の表示は `@reboot` が担当します。

**Q. なぜ `sleep 60` が必要?**
表示はログイン中の端末にしか届かないからです。起動直後は、まだ誰もログインしていません。

---

## 3. monitoring.sh を 1 行ずつ

### 先に覚える記号

| 書き方 | 意味 |
|---|---|
| `x=$(コマンド)` | コマンドの結果を変数 `x` に入れる(`=` の前後に空白を入れない) |
| `A \| B` | A の出力を B の入力に渡す |
| `2>/dev/null` | エラーの表示を捨てる |
| `A && B \|\| C` | A が成功したら B、失敗したら C(B が失敗したときも C) |
| `awk '{print $2}'` | 空白で区切った 2 列目を表示する |
| `<<MSG ... MSG` | 間の文章をまとめて入力として渡す(ヒアドキュメント) |

### 各行

| 項目 | コマンド | 説明 |
|---|---|---|
| 物理 CPU | `lscpu -p=SOCKET \| grep -v '^#' \| sort -u \| wc -l` | ソケット番号の一覧 → `#` の行を除く → 重複を消す → 行数を数える |
| vCPU | `nproc --all` | 仮想 CPU の数 |
| メモリ | `free -m \| awk '/^Mem:/ {...}'` | `Mem:` で始まる行の、使用量 `$3` と合計 `$2` を使う |
| ディスク | `df -BM -x tmpfs ... --total` | `-BM` は MB 単位、`-x` はメモリ上の領域などを除外、`--total` は合計行を追加 |
| CPU 使用率 | `vmstat 1 2 \| tail -n 1` | 1 秒間隔で 2 回測り、最後の行を使う。15 列目がアイドル率なので 100 から引く |
| 起動日時 | `uptime -s \| cut -c 1-16` | 先頭の 16 文字で、分までを取る |
| LVM | `lsblk -o TYPE \| grep -q lvm` | `-q` は何も表示せず、見つかったかどうかだけを返す |
| TCP 接続 | `ss -Htn state established \| wc -l` | `H` は見出しなし、`t` は TCP、`n` は数字で表示 |
| ユーザー数 | `who \| awk '{print $1}' \| sort -u \| wc -l` | 同じ人が 2 か所でログインしていても 1 と数える |
| IP / MAC | `hostname -I`、`ip link \| awk '/ether/ {print $2; exit}'` | それぞれ最初の 1 つを取る |
| sudo の回数 | `grep -c 'COMMAND=' ログ` | `-c` は一致した行の数 |

**Q. なぜ `vmstat` を 2 回測る?**
1 回目は起動してからの平均だからです。今の使用率は 2 回目に出ます。

**Q. 最後の `for` は何をしている?**
`who` から SSH の端末(`pts/0` など)を取り出し、1 つずつメッセージを書き込みます。Linux では端末もファイルとして扱えるので、`> /dev/pts/0` で表示できます。

**Q. `wall` だけではだめだった理由は?**
Debian 13 の `wall` を試すと、VM の画面には出ましたが、SSH の画面には出ませんでした。`loginctl` で見ると SSH のセッションの `TTY` が `-` だったので、送り先の端末が分からないためだと考えています。

**Q. なぜ `LC_ALL=C` と `PATH` を書く?**
`LC_ALL=C` は、出力を英語の決まった形にそろえるためです。`PATH` は、cron の実行環境ではコマンドを探す場所が少ないためです。

---

## 4. 操作の練習

答えを見ずにできるか試し、できたら印を付けます。

> **注意**:VM を起動すると署名が変わります。必ずこの章の最後の手順で元に戻します。

- [ ] 新しいユーザー `alice` を作り、期限の設定を確認する
- [ ] `alice` に弱いパスワードを設定しようとして、拒否されるのを見る
- [ ] グループ `team` を作り、`alice` を入れて確認する
- [ ] `alice` に sudo を許可する
- [ ] `alice` で SSH ログインし、root では拒否されることを確認する
- [ ] sudo でわざとパスワードを間違え、独自メッセージを見る
- [ ] sudo を実行し、ログが増えることを確認する
- [ ] UFW でポートを 1 つ開け、一覧で確認してから削除する
- [ ] ホスト名を変えて再起動し、元に戻す
- [ ] `monitoring.sh` を毎分実行に変え、元に戻す
- [ ] スクリプトを変更せずに、起動時も動かないようにして、元に戻す

<details>
<summary>答え</summary>

```bash
# ユーザーとグループ
sudo adduser alice
sudo chage -l alice                  # 2、30、7 になっているか
sudo passwd alice                    # 弱いものを入れて BAD PASSWORD を見る
sudo groupadd team
sudo usermod -aG team alice
sudo usermod -aG sudo alice
id alice

# SSH(学校の PC で実行)
ssh alice@127.0.0.1 -p 4242
ssh root@127.0.0.1 -p 4242           # 拒否される

# sudo
sudo -k                              # パスワードの記憶を消す
sudo ls                              # わざと間違える
sudo tail -n 4 /var/log/sudo/sudo.log

# UFW
sudo ufw allow 5000
sudo ufw status numbered
sudo ufw delete allow 5000

# ホスト名
sudo hostnamectl set-hostname alice42
sudo nano /etc/hosts                 # 127.0.1.1 の行も変える
sudo reboot

# cron
sudo crontab -e                      # */10 を * に変えると毎分
sudo systemctl disable --now cron    # 止める
sudo systemctl enable --now cron     # 元に戻す
```

</details>

### 練習が終わったら元に戻す

VM を `sudo shutdown now` で止め、VirtualBox で「電源オフ」になってから、学校の PC で実行します。

```bash
cp /goinfre/tfujikaw/vms-backup/Born2beroot.vdi /sgoinfre/tfujikaw/vms/Born2beroot/Born2beroot.vdi
sha1sum /sgoinfre/tfujikaw/vms/Born2beroot/Born2beroot.vdi | awk '{print $1}' | diff - ~/b2b/signature.txt
VBoxManage snapshot Born2beroot list
```

`diff` が何も出さず、スナップショットもなければ元どおりです。練習を始める前に、コピー(`/goinfre/...`)が残っていることも確認します。

---

## 5. 小さな変更の練習

サブジェクトには、その場で小さな変更を頼まれることがあると書かれています。まず自分で考えてから答えを見ます。

1. 表示に現在の日時を 1 行加える
2. 起動してからの経過時間を加える
3. ユーザー数を、重複を除かずログイン数で表示する
4. ディスクの使用率が 80% 以上なら警告を出す

<details>
<summary>答え</summary>

```bash
# 1. 変数を作り、MSG の中に「#Date: $now」を加える
now=$(date '+%Y-%m-%d %H:%M')

# 2. MSG の中に「#Uptime: $up」を加える
up=$(uptime -p)

# 3. sort -u と awk を外す
users=$(who | wc -l)

# 4. MSG の中に「#Disk alert: $alert」を加える
use=$(df -x tmpfs -x devtmpfs -x efivarfs --total 2>/dev/null | awk '/^total/ {print $5 + 0}')
alert=no
if [ "$use" -ge 80 ]; then
	alert=yes
fi
```

4 の `$5 + 0` は、`11%` を数字の `11` に変えるためです。`-ge` は「以上」という意味です。

</details>

---

## 6. 実際につまずいたこと

自分の経験として話せると、理解していることが伝わります。

| 起きたこと | 原因 | 学んだこと |
|---|---|---|
| スクリプトが `無料: command not found` で止まった | コピー元で `free` などが日本語に翻訳されていた | まずスクリプト単体で動かし、エラーを読む |
| 起動時に表示されなかった | `sleep` がなく、誰もログインしていない時点で実行された | 「動いていない」と「見えていない」は違う |
| SSH の画面にだけ表示されなかった | `wall` が SSH の端末に届いていなかった | `who` と `loginctl` で端末を調べられる |
| `sudo cat >> ファイル` が拒否された | `>>` には sudo が効かない | `sudo tee -a` を使う |
| `chage -l` の日付が 1 日前になった | 日付が UTC で記録される | 正確な時刻は `journalctl` で見る |
| 既存のユーザーの期限が変わらなかった | `login.defs` は新しいユーザーにだけ効く | 既存のユーザーには `chage` を使う |

---

## 7. 最後の確認

何も見ずに、それぞれ 30 秒ほどで説明できれば合格です。

- [ ] 仮想マシンの仕組みと目的
- [ ] Debian と Rocky の違い、Debian を選んだ理由
- [ ] apt と aptitude の違い
- [ ] AppArmor とは何か
- [ ] LVM の PV、VG、LV
- [ ] パスワードポリシーの設定場所、長所と短所
- [ ] sudo の価値と、設定した各ルールの理由
- [ ] SSH と UFW の役割
- [ ] cron の 2 行の意味
- [ ] `monitoring.sh` の好きな 3 項目の仕組み
