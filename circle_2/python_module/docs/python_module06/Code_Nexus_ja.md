# Code Nexus

**抽象アーキテクチャ：データストリームからバトル戦略まで**

> **概要：** 抽象基底クラス、メソッドのオーバーライド、サブタイプ多態性（ポリモーフィズム）を習得し、それらをシニアアーキテクトが実際に使うパターン ── 構造的型付け、抽象ファクトリ、差し替え可能なストラテジー ── を通して実践します。

バージョン: 1.0

---

## 目次

- I. はじめに
- II. AI に関する指示
- III. 全般的な指示
- IV. Exercise 0: Data Processor
- V. Exercise 1: データストリームの多態的な処理
- VI. Exercise 2: Data Pipeline
- VII. Exercise 3: エンティティのファクトリとケイパビリティ
- VIII. Exercise 4: 抽象ストラテジー
- IX. 提出と評価

---

## 第 I 章　はじめに

ようこそ Code Nexus へ、ストリームエンジニア！

時は 2087 年。巨大なデジタル都市ネオ東京では、データが量子ファイバーネットワークの中を、純粋な情報でできたネオンの川のように流れています。Code Nexus は人類最大の成果です。何十億ものデータストリームが集まり、変換され、完全な調和のうちに進化していくサイバネティックな大聖堂です。

しかし Nexus は、データを消費するだけではありません。データを「理解」します。各データストリームは、それぞれ固有のデジタル署名と振る舞いのパターンを持っています。ひとつのシステムが、どうやってこれほど多様なものを理解できるのでしょうか？

抽象クラス、ポリモーフィズム、メソッドのオーバーライド、継承階層の原則を使うことで、異なる種類のデータを同じソフトウェアのワークフローの中で扱えるようになります。

この理解は 2 つの段階で身につけていきます。まずは基礎編：抽象的なプロセッサ階層、あらゆるデータをそれを処理できるものへ振り分けるストリーム、そして「正しく振る舞いさえすれば」どんなエクスポーターでも受け入れるプラグインシステムです。

次にアーキテクチャ編。Nexus の奥深くでは戦闘サンドボックスが動いており、合成エンティティ同士を戦わせるシミュレーションによってエンジンの負荷テストを行っています。これらのエンティティも単なるクラス階層のひとつにすぎませんが、基礎だけでは答えられない問いを教えてくれます：
- 誰がオブジェクトを生成してよいのか？
- 型の家系図（継承関係）を壊さずに、その型に追加の能力を取り付けるにはどうすればよいか？
- 呼び出し側のコードに一切知られることなく、実行時にアルゴリズムを差し替えるにはどうすればよいか？

未来へようこそ。Code Nexus へようこそ。

---

## 第 II 章　AI に関する指示

### ● 背景

学習の過程で、AI はさまざまな作業を手助けしてくれます。AI ツールのさまざまな機能や、それが自分の作業をどう支えてくれるのかを時間をかけて探ってみてください。ただし、常に慎重に扱い、結果を批判的に評価してください。コードであれ、ドキュメントであれ、アイデアであれ、技術的な説明であれ、自分の質問が適切だったか、生成された内容が正確かどうかは完全には確信できません。ピア（仲間）は、ミスや見落としを防ぐための貴重な存在です。

### ● 主なメッセージ

- ☛ 繰り返しの作業や面倒な作業を減らすために AI を使う。
- ☛ 将来のキャリアに役立つプロンプト作成スキル（コーディング・非コーディングの両方）を伸ばす。
- ☛ AI システムの仕組みを学び、よくあるリスク・バイアス・倫理的な問題を予測して避けられるようにする。
- ☛ ピアと一緒に作業しながら、技術的スキルとパワースキル（対人・協働スキル）の両方を引き続き伸ばす。
- ☛ AI が生成した内容は、自分が完全に理解し、責任を持てるものだけを使う。

### ● 学習者のルール

- AI ツールを探り、その仕組みを理解する時間を取ること。そうすることで倫理的に使い、潜在的なバイアスを減らせる。
- プロンプトを書く前に問題についてよく考えること。そうすれば、正確な用語を使って、より明確で詳細かつ的確なプロンプトを書ける。
- AI が生成したものは、体系的に確認・レビュー・疑問視・テストする習慣を身につけること。
- 常にピアレビューを求めること。自分だけの検証に頼らない。

### ● このフェーズで得られるもの

- 汎用的なプロンプトスキルと、特定分野向けのプロンプトスキルの両方を伸ばす。
- AI ツールを効果的に使って生産性を高める。
- 計算論的思考、問題解決力、適応力、協働力を引き続き強化する。

### ● コメントと例

- 試験や評価など、本当に理解していることを示さなければならない場面に定期的に出会います。準備をして、技術的スキルと対人スキルの両方を伸ばし続けてください。
- 自分の考えを説明し、ピアと議論することで、理解の穴が見つかることがよくあります。ピアラーニングを優先してください。
- AI ツールはあなた固有の状況を知らないことが多く、一般的な回答をしがちです。同じ環境にいるピアのほうが、より的確で正確な意見をくれます。
- AI は最もありそうな答えを生成しがちですが、ピアは別の視点や貴重なニュアンスを与えてくれます。品質チェックの場としてピアを頼りにしてください。

> ✓ **良い例：**
> AI に「ソート関数はどうテストすればいい？」と聞く。いくつかのアイデアが返ってくる。それを試し、結果をピアと一緒に確認する。2 人でやり方を改善する。

> ✗ **悪い例：**
> AI に関数をまるごと書かせて、プロジェクトにコピペする。ピア評価のときに、それが何をしているのか、なぜそうなのかを説明できない。信用を失い、プロジェクトも不合格になる。

> ✓ **良い例：**
> パーサーの設計に AI を使う。そのあとピアと一緒にロジックを一つずつ確認する。バグを 2 つ見つけ、一緒に書き直す。より良く、よりきれいで、完全に理解できたコードになる。

> ✗ **悪い例：**
> プロジェクトの重要な部分のコードを Copilot に生成させる。コンパイルは通るが、パイプをどう扱っているのか説明できない。評価のときに正当性を説明できず、プロジェクトは不合格になる。

---

## 第 III 章　全般的な指示

- プロジェクトは Python 3.10 以降で書くこと。
- プロジェクトは flake8 のコーディング規約に従うこと。
- すべてのコードに網羅的な型アノテーションを付けること。`mypy` で確認すること。
- 例外処理によって、データストリームが壊れないよう保護すること。
- 許可されている import：`abc` と `typing`。外部ライブラリは禁止。
- すべての標準クラス・コレクションとそのメソッド（int, str, list, dict など）は使用可。
- 組み込み関数はすべて使用可。ただし `eval()` と `exec()` は除く。

> **前提条件：** Exercise 3 と 4 はパッケージとして作り、互いに import し合います。`__init__.py` や、パッケージが何を外部に公開するかの扱いに自信がない場合は、先にパッケージングのプロジェクトを終わらせてください。

Exercise 0〜2 はリポジトリのルートに置く単一ファイルで、それぞれ前の Exercise を改良したものです。Exercise 3 と 4 はパッケージで、それぞれに `__init__.py` ファイルが**必須**です。テスト用スクリプトはすべてリポジトリのルートに置きます。

プロジェクト終了時、ディレクトリ構成は次のようになっているはずです：

```
.
|-- data_processor.py
|-- data_stream.py
|-- data_pipeline.py
|-- ex3
|   |-- __init__.py
|   `-- (この Exercise に必要なすべてのファイル)
|-- battle.py
|-- capacitor.py
|-- ex4
|   |-- __init__.py
|   `-- (この Exercise に必要なすべてのファイル)
`-- tournament.py
```

---

## 第 IV 章　Exercise 0: Data Processor

| 項目 | 内容 |
|---|---|
| Exercise | 0 |
| ディレクトリ | data_processor |
| 提出ファイル | `data_processor.py` |
| 使用可 | builtins, 標準型, `import typing`, `import abc` |

**エンジニアリング・ブリーフィング：** Code Nexus へようこそ！ データ処理システムの土台を作りましょう。基本となるプロセッサのアーキテクチャを作り、異なるデータ型が、それぞれ固有の特性を保ちながら共通の処理インターフェースを共有できることを示してください。

この Exercise では、ABC（Abstract Base Class：抽象基底クラス）を使った抽象クラスが必要です。まずは共通インターフェースを持つ別々のクラスを作ります。次の Exercise で、それらを同じワークフローにまとめます。

次のアーキテクチャを構築してください：

- `ABC` を継承し、共通の処理インターフェースを定義する抽象クラス `DataProcessor`。
- `DataProcessor` クラスを継承し、それぞれ異なる種類のデータを処理する 3 つの特化クラス `NumericProcessor`、`TextProcessor`、`LogProcessor`。
- `DataProcessor` に 2 つの抽象メソッド：
  - `validate`：入力データがそのデータプロセッサにとって適切かどうかをチェックする。
  - `ingest`：入力データを処理する。
  - 各特化クラスはこれらのメソッドをオーバーライドする必要がある。
- `DataProcessor` に 1 つの通常メソッド：取り込んだデータを出力する `output`。

次の制約に従ってください：

- `validate` メソッドは、`DataProcessor` クラスで `validate(self, data: Any) -> bool` として定義する。特化クラスでオーバーライドするメソッドも同じシグネチャにする。どんなデータが送られてくるかわからず、あらゆる型を受け付ける必要があるためである。このメソッドは、渡されたデータをこのデータプロセッサが取り込めるかどうかを示す bool を返す。
- `ingest` メソッドは、`DataProcessor` クラスで `ingest(self, data: Any) -> None` として定義する。特化クラスでオーバーライドするメソッドは、それぞれが受け付ける型に合わせた独自のシグネチャを持つ。ユーザーが `ingest` を呼ぶ前にデータを検証せず、不正なデータを渡した場合は、例外を送出しなければならない。
- `output` メソッドは、`DataProcessor` クラスで `output(self) -> tuple[int, str]` として定義する。特化クラスでオーバーライドする必要はない。
- `NumericProcessor` は、int、float、およびそれらのリスト（型が混在したリストを含む）を取り込む。データを文字列に変換して内部に保存し（各要素は別々に保持する）、`output` メソッドで 1 件ずつ取り出されるのを待つ。オーバーライドする `ingest` メソッドのシグネチャは、受け付ける型を反映していなければならない。
- `TextProcessor` は、str と文字列のリストを取り込む。データを内部に保存し（各要素は別々に保持する）、`output` メソッドで 1 件ずつ取り出されるのを待つ。オーバーライドする `ingest` メソッドのシグネチャは、受け付ける型を反映していなければならない。
- `LogProcessor` は、キーと値がともに文字列の dict、およびそのリストを取り込む。データを文字列に変換して内部に保存し（各要素は別々に保持する）、`output` メソッドで 1 件ずつ取り出されるのを待つ。オーバーライドする `ingest` メソッドのシグネチャは、受け付ける型を反映していなければならない。
- `output` メソッドは、データプロセッサ内部に保存されているデータのうち最も古いものを、そのデータプロセッサ内での処理順位（番号）と一緒に取り出す。取り出したデータはデータプロセッサから削除される。

最後に、アーキテクチャをテストしてください：

- 各特化クラスのインスタンスを作成する。
- 各クラスについて、`validate` メソッドで有効なデータと無効なデータをテストする。
- 事前の検証なしで、少なくとも 1 つの無効なデータを `ingest` メソッドに渡し、例外が送出されることを確認する。これにより mypy の警告が 1 つ出るが、意図的なものである。
- 各データプロセッサにさまざまなデータを取り込ませ、`output` で取り出す。

**実行例：**

```
$> python3 data_processor.py
=== Code Nexus - Data Processor ===

Testing Numeric Processor...
 Trying to validate input '42': True
 Trying to validate input 'Hello': False
 Test invalid ingestion of string 'foo' without prior validation:
 Got exception: Improper numeric data
 Processing data: [1, 2, 3, 4, 5]
 Extracting 3 values...
 Numeric value 0: 1
 Numeric value 1: 2
 Numeric value 2: 3

Testing Text Processor...
 Trying to validate input '42': False
 Processing data: ['Hello', 'Nexus', 'World']
 Extracting 1 value...
 Text value 0: Hello

Testing Log Processor...
 Trying to validate input 'Hello': False
 Processing data: [{'log_level': 'NOTICE', 'log_message': 'Connection to server'}, {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'}]
 Extracting 2 values...
 Log entry 0: NOTICE: Connection to server
 Log entry 1: ERROR: Unauthorized access!!
```

---

## 第 V 章　Exercise 1: データストリームの多態的な処理

| 項目 | 内容 |
|---|---|
| Exercise | 1 |
| ディレクトリ | data_stream |
| 提出ファイル | `data_stream.py` |
| 使用可 | builtins, 標準型, `import typing`, `import abc` |

**エンジニアリング・ブリーフィング：** 複数のデータ型を同時に扱える、適応型のストリーム処理ワークフローを作るときが来ました。

Exercise 0 のコードを使い、次のように改良してください：

- 異なる型が混在したデータストリームを受け取り、ポリモーフィックな振る舞いを使って各要素を適切なデータプロセッサへ振り分ける `DataStream` クラスを作成する。
- このクラスは、データストリームを処理するための新しいデータプロセッサを登録できる次のメソッドを実装する：
  ```python
  def register_processor(self, proc: DataProcessor) -> None:
  ```
- このクラスは次のメソッドを実装する。引数として受け取ったリストの各要素を解析し、登録済みの適切なデータプロセッサへ送る。どのデータプロセッサも処理できない要素があれば、エラーメッセージを表示する。
  ```python
  def process_stream(self, stream: list[typing.Any]) -> None:
  ```
- 最後に、ストリームの統計情報を表示するための次のメソッドを実装する：
  ```python
  def print_processors_stats(self) -> None:
  ```
- データストリームが正しく処理されることを示すテストシナリオを作成する。登録済みデータプロセッサの統計を表示し、各データプロセッサの `output` メソッドを使って要素を消費し、更新後の統計を表示する。

**実行例：**

```
$> python3 data_stream.py
=== Code Nexus - Data Stream ===

Initialize Data Stream...
== DataStream statistics ==
No processor found, no data

Registering Numeric Processor

Send first batch of data on stream: ['Hello world', [3.14, -1, 2.71], [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}], 42, ['Hi', 'five']]
DataStream error - Can't process element in stream: Hello world
DataStream error - Can't process element in stream: [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}]
DataStream error - Can't process element in stream: ['Hi', 'five']
== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 4 on processor

Registering other data processors
Send the same batch again
== DataStream statistics ==
Numeric Processor: total 8 items processed, remaining 8 on processor
Text Processor: total 3 items processed, remaining 3 on processor
Log Processor: total 2 items processed, remaining 2 on processor

Consume some elements from the data processors: Numeric 3, Text 2, Log 1
== DataStream statistics ==
Numeric Processor: total 8 items processed, remaining 5 on processor
Text Processor: total 3 items processed, remaining 1 on processor
Log Processor: total 2 items processed, remaining 1 on processor
```

> **考えてみよう：** ポリモーフィズムによって、`DataStream` はストリーム内の異なるデータ型を、それぞれの具体的な実装を知らないまま扱えます。それはどのような仕組みによるものでしょうか？ この設計のメリットは何でしょうか？

---

## 第 VI 章　Exercise 2: Data Pipeline

| 項目 | 内容 |
|---|---|
| Exercise | 2 |
| ディレクトリ | data_pipeline |
| 提出ファイル | `data_pipeline.py` |
| 使用可 | builtins, 標準型, `import typing`, `import abc` |

**エンジニアリング・ブリーフィング：** 基礎編の最後の課題は、これまでのすべてを統合し、エンタープライズ規模でポリモーフィックなアーキテクチャを使いこなせることを示す、完全なデータ処理パイプラインを作ることです。

Exercise 1 のコードを使い、完全なデータパイプラインになるよう改良してください。`DataStream` クラスはすでに入力ストリームを正しく扱えています。次はパイプラインの出力部分を扱う必要があります。これは、エクスポート用クラスのプラグインシステムによって実現します。各プラグインはダックタイピングによってエクスポート互換になります。

次のものを実装してください：

- 特殊なクラス `Protocol` を継承した、新しい `ExportPlugin` クラス。
- このクラスは次のメソッドを定義する。これは各エクスポートプラグインが満たすべき制約として機能する：
  ```python
  def process_output(self, data: list[tuple[int, str]]) -> None:
  ```
  引数 `data` の型はタプルのリストで、`DataProcessor` クラスの `output` メソッドの戻り値に対応している。
- `DataStream` クラスに次のメソッドを新たに実装する。`process_stream` を呼んだ後に使うもので、登録済みのすべてのデータプロセッサからそれぞれ `nb` 個の要素を消費し、渡された互換プラグインを使ってエクスポートする。
  ```python
  def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
  ```
- 少なくとも CSV エクスポートプラグインと JSON エクスポートプラグインを作成する。これらのプラグインのために特定のモジュールを import する必要はなく、有効な CSV 文字列・JSON 文字列を手作業で組み立てること。

**実行例：**

```
$> python3 data_pipeline.py
=== Code Nexus - Data Pipeline ===

Initialize Data Stream...

== DataStream statistics ==
No processor found, no data

Registering Processors

Send first batch of data on stream: ['Hello world', [3.14, -1, 2.71], [{'log_level': 'WARNING', 'log_message': 'Telnet access! Use ssh instead'}, {'log_level': 'INFO', 'log_message': 'User wil is connected'}], 42, ['Hi', 'five']]

== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 4 on processor
Text Processor: total 3 items processed, remaining 3 on processor
Log Processor: total 2 items processed, remaining 2 on processor

Send 3 processed data from each processor to a CSV plugin:
CSV Output:
3.14,-1,2.71
CSV Output:
Hello world,Hi,five
CSV Output:
WARNING: Telnet access! Use ssh instead,INFO: User wil is connected

== DataStream statistics ==
Numeric Processor: total 4 items processed, remaining 1 on processor
Text Processor: total 3 items processed, remaining 0 on processor
Log Processor: total 2 items processed, remaining 0 on processor

Send another batch of data: [21, ['I love AI', 'LLMs are wonderful', 'Stay healthy'], [{'log_level': 'ERROR', 'log_message': '500 server crash'}, {'log_level': 'NOTICE', 'log_message': 'Certificate expires in 10 days'}], [32, 42, 64, 84, 128, 168], 'World hello']

== DataStream statistics ==
Numeric Processor: total 11 items processed, remaining 8 on processor
Text Processor: total 7 items processed, remaining 4 on processor
Log Processor: total 4 items processed, remaining 2 on processor

Send 5 processed data from each processor to a JSON plugin:
JSON Output:
{"item_3": "42", "item_4": "21", "item_5": "32", "item_6": "42", "item_7": "64"}
JSON Output:
{"item_3": "I love AI", "item_4": "LLMs are wonderful", "item_5": "Stay healthy", "item_6": "World hello"}
JSON Output:
{"item_2": "ERROR: 500 server crash", "item_3": "NOTICE: Certificate expires in 10 days"}

== DataStream statistics ==
Numeric Processor: total 11 items processed, remaining 3 on processor
Text Processor: total 7 items processed, remaining 0 on processor
Log Processor: total 4 items processed, remaining 0 on processor
```

> **考えてみよう：** `DataProcessor` は ABC で、`ExportPlugin` は Protocol です。どちらも「クラスが何を提供しなければならないか」を制約します。実際の違いは何でしょうか？ そして、なぜプラグインシステムには後者（Protocol）が向いているのでしょうか？

---

## 第 VII 章　Exercise 3: エンティティのファクトリとケイパビリティ

| 項目 | 内容 |
|---|---|
| Exercise | 3 |
| ディレクトリ | ex3 |
| 提出ファイル | `battle.py`、`capacitor.py`、必要なファイルをすべて含むパッケージとしての `ex3/` |
| 使用可 | builtins, 標準型, `import typing`, `import abc` |

**エンジニアリング・ブリーフィング：** ここからはデータの世界を離れ、Nexus の戦闘サンドボックスへ移ります。ここでは合成エンティティ同士を戦わせるシミュレーションによって、エンジンの負荷テストを行っています。

抽象的な階層の書き方はもう知っていますね。Exercise 0 で作りました。この Exercise では、その階層が答えを出せずに残した 2 つの問いに答えます。

1. **誰がオブジェクトを生成するのか。** エンティティにはファミリー（系統）があり、進化もします。呼び出し側のコードは、自分がどの具象クラスを受け取るのかを知る必要があってはいけません（**抽象ファクトリパターン**）。
2. **ある型に能力を与えるにはどうするか。** しかも、その能力が世の中のすべてのエンティティに備わっているかのように見せかけずに（**独立した抽象クラスとして持つケイパビリティ**）。

`ex3/` パッケージに次のものを実装してください：

- 抽象クラス `Creature`（`ABC` を継承）。エンティティの名前とタイプを保持する属性、抽象メソッド `attack`、そして名前とタイプから決まった形式のメッセージを組み立てて返す具象メソッド `describe` を持つ。
- `Creature` を継承する 2 つの普通の具象エンティティ：`Flameling` と `Pyrodon`（それぞれの `attack` は適切なメッセージを返す。実行例を参照）。
- `transform` と `revert` の抽象メソッドを定義する抽象クラス `TransformCapability`（`ABC` を継承）。これは `Creature` を継承してはならない。能力をすべてのエンティティに強制すべきではないからである。変身状態は属性で保持し、その状態によって `attack` が返す内容が変わる。
- `Creature` と `TransformCapability` の両方を継承する 2 つの具象エンティティ：`Shiftling` と `Morphagon`。
- `create_base` と `create_evolved` の抽象メソッドを持つ抽象クラス `CreatureFactory`（`ABC` を継承）。
- `CreatureFactory` を継承する 2 つの具象ファクトリ：
  - `FlameFactory`（基本形は `Flameling`、進化形は `Pyrodon`）
  - `TransformCreatureFactory`（基本形は `Shiftling`、進化形は `Morphagon`）
- `ex3` パッケージはファクトリだけを公開し、具象エンティティは決して公開しないこと。

> エンティティやファクトリの名前は別のものにしても構いません。ただし、デザインパターン（抽象ファクトリ、および `Creature` を継承しないケイパビリティ）が正しく実装されていることが条件です。

`battle.py`（リポジトリのルート）は、ファクトリのインターフェースをテストします：

- 両方のファクトリをインスタンス化する。
- ファクトリを 1 つ受け取り、基本形、次に進化形のエンティティを生成して、それぞれに `describe` と `attack` をさせる関数を 1 つ用意する。
- ファクトリを 2 つ受け取り、それぞれの基本形エンティティを戦わせる関数をもう 1 つ用意する。

**実行例：**

```
$> python3 battle.py
Testing factory
Flameling is a Fire type Creature
Flameling uses Ember!
Pyrodon is a Fire/Flying type Creature
Pyrodon uses Flamethrower!

Testing factory
Shiftling is a Normal type Creature
Shiftling attacks normally.
Morphagon is a Normal/Dragon type Creature
Morphagon attacks normally.

Testing battle
Flameling is a Fire type Creature
 vs.
Shiftling is a Normal type Creature
 fight!
Flameling uses Ember!
Shiftling attacks normally.
```

`capacitor.py`（ルート）は、変身ケイパビリティを動かして確認します：

- 変身ファクトリを作成し、その基本形と進化形のエンティティを生成する。
- それぞれについて：`describe`、`attack`、`transform`、もう一度 `attack`、`revert` の順に実行する。

**実行例：**

```
$> python3 capacitor.py
Testing Creature with transform capability

 base:
Shiftling is a Normal type Creature
Shiftling attacks normally.
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.

 evolved:
Morphagon is a Normal/Dragon type Creature
Morphagon attacks normally.
Morphagon morphs into a dragonic battle form!
Morphagon unleashes a devastating morph strike!
Morphagon stabilizes its form.
```

> **考えてみよう：** ケイパビリティは、意図的に `Creature` ではない抽象クラスにしています。もし `transform` と `revert` を `Creature` 基底クラスに置いていたら、何が壊れたり、何ができなくなったりするでしょうか？

---

## 第 VIII 章　Exercise 4: 抽象ストラテジー

| 項目 | 内容 |
|---|---|
| Exercise | 4 |
| ディレクトリ | ex4 |
| 提出ファイル | `tournament.py`、必要なファイルをすべて含むパッケージとしての `ex4/` |
| 使用可 | builtins, 標準型, `import typing`, `import abc` |

前の Exercise で見たように、ケイパビリティを持つエンティティは振る舞いが異なります。変身できるエンティティは「変身 → 攻撃 → 元に戻る」を行い、普通のエンティティはただ攻撃するだけです。

いつか異なるファミリーからエンティティを集めてトーナメントで戦わせる日が来たら、バトルのコードは各ケイパビリティを把握している必要があるでしょう。……本当にそうでしょうか？ ここで**抽象ストラテジーパターン**を使いましょう。

`ex4/` パッケージに次のものを実装してください：

- `act` と `is_valid` の抽象メソッドを定義する抽象クラス `BattleStrategy`（`ABC` を継承）。`is_valid` は、エンティティがそのストラテジーに適しているかどうかを bool で返す。`act` はトーナメントから呼ばれる。
- `BattleStrategy` を継承する 2 つの具象ストラテジー：
  - `NormalStrategy`：どのエンティティにも適しており、単に `attack` を呼ぶ。
  - `AggressiveStrategy`：変身ケイパビリティを持つエンティティに適しており、変身 → 攻撃 → 元に戻る、を行う。
- そのストラテジーに適していないエンティティで `act` が呼ばれた場合は、わかりやすいメッセージを持つ専用の例外を送出する。

> ストラテジーは、ケイパビリティを `isinstance` で確認します。具体的なファミリー（具象クラス）で確認してはいけません。ストラテジーを追加しても構いませんが、普通のストラテジー 1 つと、ケイパビリティを考慮するストラテジー 1 つが必ず含まれていること。

`tournament.py` スクリプト（ルート）では次のことを行います：

- `ex3` のエンティティファクトリと、各ストラテジーを作成する。
- バトル用の関数を 1 つだけ定義する。この関数は対戦者のリストを受け取る（各対戦者は `CreatureFactory` と `BattleStrategy` のタプル）。各対戦者を他のすべての対戦者と 1 回ずつ対戦させ、各エンティティのストラテジーを適用し、エンティティとストラテジーの組み合わせが不正な場合は中断する。

**実行例：**

```
$> python3 tournament.py
Tournament 0 (basic)
[ (Flameling+Normal), (Shiftling+Aggressive) ]
*** Tournament ***
2 opponents involved

* Battle *
Flameling is a Fire type Creature
 vs.
Shiftling is a Normal type Creature
 now fight!
Flameling uses Ember!
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.

Tournament 1 (error)
[ (Shiftling+Aggressive), (Flameling+Aggressive) ]
*** Tournament ***
2 opponents involved

* Battle *
Shiftling is a Normal type Creature
 vs.
Flameling is a Fire type Creature
 now fight!
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
Battle error, aborting tournament: Invalid Creature 'Flameling' for this aggressive strategy
```

> **考えてみよう：** トーナメントのコードは、エンティティがどのファミリーに属しているかを一切確認しません。それなのに、各エンティティは異なる戦い方をします。その判断はどこへ移ったのでしょうか？ そして、新しいケイパビリティが追加される日に、それはどんなメリットをもたらすでしょうか？

---

## 第 IX 章　提出と評価

いつもどおり、課題を Git リポジトリに提出してください。ディフェンス（評価）では、リポジトリ内の成果物だけが評価対象になります。ファイル名が正しいかどうか、ためらわずに再確認してください。

> 評価では、次のことを求められる可能性があります：ポリモーフィックな振る舞いの説明、メソッドのオーバーライドの実演、新しいデータ型・新しいエンティティファミリー・新しいストラテジーを追加するシステムの拡張、処理の振る舞いの変更。継承によって、コードを再利用しつつ振る舞いを特化させられる仕組みを理解しておいてください。また、各デザインパターン（抽象ファクトリ、ケイパビリティ、抽象ストラテジー）がそもそもなぜ存在するのかも理解しておいてください。

> 提出が必要なのは、この課題で要求されているファイルだけです。
