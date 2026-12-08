# Data Archivist（データ・アーキビスト）
**サイバー・アーカイブにおけるデジタル保存**

**概要：** ファイル操作を身につけ、データストリームを管理し、情報を守る堅牢なアーカイブシステムを構築することで、デジタルの知識を保存しよう。

**バージョン：** 3.0

---

## 目次
- I はじめに
- II AIに関する指示
- III 共通の指示
  - III.1 一般ルール
  - III.2 出力仕様
- IV 演習0：古代テキストの復元
- V 演習1：アーカイブの作成
- VI 演習2：ストリーム管理
- VII 演習3：保管庫のセキュリティ
- VIII 提出

---

## 第I章 はじめに

サイバー・アーカイブへようこそ！

2087年、人類にとって最大の財産は金でもダイヤモンドでもなく、データです。昔のミームから量子アルゴリズムまで、あらゆるデジタルの知識が巨大なサイバー・アーカイブに保管されています。しかし、データは壊れやすいものです。きちんと保存しなければ、デジタルの虚空へ永遠に消えてしまいます。

そこであなたの出番です。データ・アーキビストとしてのあなたの任務は、ファイル操作という古の技を習得し、どんな知識も失われないようにすることです。

道具はシンプルですが強力です。データ保管庫を開く、中身を読む、新しいアーカイブを書き込む、そして何より重要なのは、想定外の事態が起きても貴重な情報を失わずに対処することです。

アーカイブはあなたを頼りにしています！

---

## 第II章 AIに関する指示

### ● 背景
学習の過程で、AIはさまざまな作業の助けになります。AIツールのいろいろな機能や、それが作業をどう支援できるかを時間をかけて試してみてください。ただし、常に慎重に扱い、結果を批判的に評価してください。コードでも、ドキュメントでも、アイデアでも、技術的な説明でも、質問の仕方が適切だったか、生成された内容が正確かを完全に確信することはできません。ピア（仲間）は、間違いや見落としを防ぐための貴重な存在です。

### ● 主なメッセージ
- ☛ 繰り返しの多い作業や退屈な作業を減らすためにAIを使う。
- ☛ 将来のキャリアに役立つプロンプトのスキル（コーディング用・非コーディング用の両方）を伸ばす。
- ☛ AIシステムの仕組みを学び、よくあるリスク・バイアス・倫理的な問題を予測して避けられるようにする。
- ☛ 仲間と一緒に取り組むことで、技術スキルとパワースキル（対人スキルなど）の両方を伸ばし続ける。
- ☛ 完全に理解し、責任を持てるAI生成コンテンツだけを使う。

### ● 学習者のルール
- AIツールを時間をかけて試し、その仕組みを理解すること。そうすることで、倫理的に使い、潜在的なバイアスを減らせる。
- プロンプトを書く前に問題についてよく考えること。そうすることで、正確な用語を使い、より明確で詳しく、的を射たプロンプトが書ける。
- AIが生成したものは何であれ、確認し、見直し、疑い、テストする習慣を身につけること。
- 常にピアレビューを受けること。自分だけの確認に頼らない。

### ● このフェーズで得られるもの
- 汎用的なプロンプトのスキルと、特定分野向けのプロンプトのスキルを伸ばす。
- AIツールを効果的に使って生産性を高める。
- 計算論的思考、問題解決力、適応力、協働する力を引き続き強化する。

### ● コメントと例
- 試験や評価など、本当に理解していることを示さなければならない場面に定期的に出会います。準備しておき、技術スキルと対人スキルの両方を伸ばし続けましょう。
- 自分の考えを説明したり、仲間と議論したりすると、理解の穴が見つかることがよくあります。ピアラーニングを優先しましょう。
- AIツールはあなた固有の状況を知らないことが多く、一般的な回答をしがちです。同じ環境にいる仲間のほうが、より的確で正確な意見をくれます。
- AIは「最もありがちな答え」を出しがちですが、仲間は別の視点や大事な細かい違いを教えてくれます。品質チェックの役として仲間を頼りましょう。

**✓ 良い例：**
AIに「ソート関数はどうテストすればいい？」と聞く。いくつかアイデアが返ってくる。それを試し、結果を仲間と一緒に見直す。二人でやり方を改善する。

**✗ 悪い例：**
AIに関数をまるごと書かせて、プロジェクトにコピペする。ピア評価で、それが何をしているのか、なぜそうなっているのかを説明できない。信用を失い、プロジェクトも不合格になる。

**✓ 良い例：**
パーサーの設計にAIを使う。そのあと仲間とロジックを一つずつ確認する。バグを2つ見つけ、一緒に書き直す。より良く、よりきれいで、完全に理解できたコードになる。

**✗ 悪い例：**
プロジェクトの重要な部分のコードをCopilotに生成させる。コンパイルは通るが、パイプをどう扱っているのか説明できない。評価で根拠を説明できず、プロジェクトは不合格になる。

---

## 第III章 共通の指示

### III.1 一般ルール
- すべてのプログラムは Python 3.10 以降で書くこと。
- コードは flake8 リンターの基準に従うこと。
- すべての関数とメソッドに型ヒントを付けること。mypy で確認すること。
- 関数は例外を適切に処理し、クラッシュしないようにすること。
- 作業は割り当てられた Git リポジトリに提出すること。
- 評価されるのはこのリポジトリ内の内容だけです。

> **上級者向けの注意：** `with` 文は演習3で導入します。それより前の演習では使ってはいけません。

> 使用してよい標準の型・コレクションは次のとおりで、それぞれに関連するすべてのメソッドとコンストラクタも使用できます：`str`, `int`, `float`, `list`, `dict`, `set`, `tuple`

### III.2 出力仕様
各演習には、推奨する出力形式を示したターミナルの実行例があります。基本的な構造は守る必要がありますが、必要な情報が保たれている限り、ファイル操作についての自分の理解を反映するようにメッセージを変えてもかまいません。

---

## 第IV章 演習0：古代テキストの復元

| 項目 | 内容 |
|---|---|
| 演習 | ft_ancient_text |
| ディレクトリ | `ex0/` |
| 提出ファイル | `ft_ancient_text.py` |
| 使用可能 | `import sys`, `sys.argv`, `len()`, `open()`, `import typing`, `typing.IO`, `io.read()`, `io.close()`, `print()` |

**任務の説明：** アーカイブは、第7保管庫で古代のデータ断片を発見しました。データ・アーキビストとしての最初の任務は、この貴重な情報がさらに劣化する前に復元することです。

コマンドラインからファイル名を受け取り、そのファイルの中身を読み込んで、`cat` コマンドと同じように表示してください。例のように、ヘッダーとフッターをいくつか追加してください。さまざまな失敗のケース（存在しないファイル、アクセスできないファイルなど）を処理する必要があります。

> `open()` が返すデータの型は何でしょう？

**実行例：**
```
$> cat ancient_fragment.txt
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
$> python3 ft_ancient_text.py
Usage: ft_ancient_text.py <file>
$> python3 ft_ancient_text.py foo
=== Cyber Archives Recovery ===
Accessing file 'foo'
Error opening file 'foo': [Errno 2] No such file or directory: 'foo'
$> python3 ft_ancient_text.py /etc/master.passwd
=== Cyber Archives Recovery ===
Accessing file '/etc/master.passwd'
Error opening file '/etc/master.passwd': [Errno 13] Permission denied: '/etc/master.passwd'
$> python3 ft_ancient_text.py ancient_fragment.txt
=== Cyber Archives Recovery ===
Accessing file 'ancient_fragment.txt'
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
File 'ancient_fragment.txt' closed.
```

---

## 第V章 演習1：アーカイブの作成

| 項目 | 内容 |
|---|---|
| 演習 | ft_archive_creation |
| ディレクトリ | `ex1/` |
| 提出ファイル | `ft_archive_creation.py` |
| 使用可能 | `import sys`, `sys.argv`, `len()`, `open()`, `import typing`, `typing.IO`, `io.read()`, `io.write()`, `io.close()`, `print()`, `input()` |

**任務の説明：** データ復元、お見事でした！次の任務は、新しいアーカイブのエントリを作成して、新しい保存手順を確立することです。

前の演習で作ったコードを使ってください。スクリプトの最後に、次のことができるようコードを改良してください：
- 各行の末尾に特別なアーカイブ文字（`#` 文字）を追加する（2087年仕様に対応させるため、ということにしておきましょう）
- 新しい内容を表示する
- 保存先のファイル名をユーザーに尋ねる。何も保存しない場合は空のままにできるようにする
- ファイル名が入力された場合は新しい内容を保存し、新しい終了メッセージを表示する

ファイルは新規作成し、すでに存在する場合は置き換えてください。

**実行例：**
```
$> python3 ft_archive_creation.py ancient_fragment.txt
=== Cyber Archives Recovery & Preservation ===
Accessing file 'ancient_fragment.txt'
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
File 'ancient_fragment.txt' closed.
Transform data:
---
[FRAGMENT 001] Digital preservation protocols established 2087#
[FRAGMENT 002] Knowledge must survive the entropy wars#
[FRAGMENT 003] Every byte saved is a victory against oblivion#
---
Enter new file name (or empty):
Not saving data.
$> python3 ft_archive_creation.py ancient_fragment.txt
=== Cyber Archives Recovery & Preservation ===
Accessing file 'ancient_fragment.txt'
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
File 'ancient_fragment.txt' closed.
Transform data:
---
[FRAGMENT 001] Digital preservation protocols established 2087#
[FRAGMENT 002] Knowledge must survive the entropy wars#
[FRAGMENT 003] Every byte saved is a victory against oblivion#
---
Enter new file name (or empty): new_fragment.txt
Saving data to 'new_fragment.txt'
Data saved in file 'new_fragment.txt'.
$> cat new_fragment.txt
[FRAGMENT 001] Digital preservation protocols established 2087#
[FRAGMENT 002] Knowledge must survive the entropy wars#
[FRAGMENT 003] Every byte saved is a victory against oblivion#
```

---

## 第VI章 演習2：ストリーム管理

| 項目 | 内容 |
|---|---|
| 演習 | ft_stream_management |
| ディレクトリ | `ex2/` |
| 提出ファイル | `ft_stream_management.py` |
| 使用可能 | `import sys`, `sys.argv`, `sys.stdin`, `sys.stdout`, `sys.stderr`, `len()`, `open()`, `import typing`, `typing.IO`, `io.read()`, `io.readline()`, `io.write()`, `io.flush()`, `io.close()`, `print()` |

**任務の説明：** アーカイブは、デジタル文明の誕生以来ずっと動き続けている3つの神聖なデータチャネルを通じて運用されています。インターネットよりも古いこれらのチャネルを使いこなしましょう！

前の演習で作ったコードを使ってください。次のように更新してください：
- 例外によって発生したエラーメッセージを、標準出力ではなくエラー出力ストリームに、わかりやすい接頭辞を付けて出力する（例を参照）
- 組み込み関数 `input()` を使わずにユーザーの入力を受け取る

**実行例：**
```
$> python3 ft_stream_management.py foo
=== Cyber Archives Recovery & Preservation ===
Accessing file 'foo'
[STDERR] Error opening file 'foo': [Errno 2] No such file or directory: 'foo'
python3 ft_stream_management.py ancient_fragment.txt
=== Cyber Archives Recovery & Preservation ===
Accessing file 'ancient_fragment.txt'
---
[FRAGMENT 001] Digital preservation protocols established 2087
[FRAGMENT 002] Knowledge must survive the entropy wars
[FRAGMENT 003] Every byte saved is a victory against oblivion
---
File 'ancient_fragment.txt' closed.
Transform data:
---
[FRAGMENT 001] Digital preservation protocols established 2087#
[FRAGMENT 002] Knowledge must survive the entropy wars#
[FRAGMENT 003] Every byte saved is a victory against oblivion#
---
Enter new file name (or empty): /etc/passwd
Saving data to '/etc/passwd'
[STDERR] Error opening file '/etc/passwd': [Errno 13] Permission denied: '/etc/passwd'
Data not saved.
```

---

## 第VII章 演習3：保管庫のセキュリティ

| 項目 | 内容 |
|---|---|
| 演習 | ft_vault_security |
| ディレクトリ | `ex3/` |
| 提出ファイル | `ft_vault_security.py` |
| 使用可能 | `open()`, `read()`, `write()`, `print()` |

**任務の説明：** 主任アーキビストがあなたの素質に目を留め、保管庫セキュリティ部門へ昇進させることにしました。ここは、真のアーキビストが実力を証明する場所です。

この演習では、ファイルを適切に扱うために `with` 文（コンテキストマネージャー）を使う必要があります。`with` 文は、エラーが起きた場合でもファイルを自動的に閉じるので、リソースのリーク（開きっぱなし）を防げます。

あらゆるファイルを安全に読み書きできる関数 `secure_archive()` を作成してください。この関数はタプル `(True|False, str)` を返します。真偽値は操作が成功したかどうかを示し、文字列はそれに対応する内容（ファイルの中身、またはエラーメッセージ）です。引数は次のとおりです：
- 必須のファイル名
- 実行する操作（読み込み or 書き込み）を示す、省略可能な `int` または `str`（どちらにするかは自由）
- ファイルに書き込む内容を表す、省略可能な文字列

評価（ディフェンス）では、コードの構造がこれらの要件に合っているかが確認されます。

**実行例：**
```
$> python3 ft_vault_security.py
=== Cyber Archives Security ===
Using 'secure_archive' to read from a nonexistent file:
(False, "[Errno 2] No such file or directory: '/not/existing/file'")
Using 'secure_archive' to read from an inaccessible file:
(False, "[Errno 13] Permission denied: '/etc/master.passwd'")
Using 'secure_archive' to read from a regular file:
(True, '[FRAGMENT 001] Digital preservation protocols established 2087\n[FRAGMENT 002] Knowledge must survive the entropy wars\n[FRAGMENT 003] Every byte saved is a victory against oblivion\n')
Using 'secure_archive' to write previous content to a new file:
(True, 'Content successfully written to file')
```

---

## 第VIII章 提出

いつもどおり、課題を Git リポジトリに提出してください。ディフェンス（評価）で評価されるのはリポジトリ内の作業だけです。ファイル名が正しいかどうか、遠慮なく再確認してください。

> 評価では、ファイル操作の説明、エラー処理の実演、`with` 文の動作の説明を求められることがあります。各演習の背景にある考え方を理解しておいてください。

> 提出するのは、課題の仕様で求められているファイルだけです。ファイル操作への理解がはっきり伝わる、きれいでシンプルなコードを書くことに集中してください。
