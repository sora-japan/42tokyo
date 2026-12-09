# The Codex（コーデックス）

## パッケージ、環境、そして錬金術師のツールチェーン

> **概要:** 密閉された実験室を用意し、試薬をそろえ、秘密を守ったうえで、自分の調合式（コード）を本物の Python パッケージとして整理します。扱う内容は、仮想環境、依存関係の管理、環境変数による設定、そしてパッケージの初期化から循環依存まで、import にまつわるあらゆる謎です。

バージョン: 1.0

---

## 目次

- I. はじめに
- II. AI に関する指示
- III. 共通の指示
- IV. Exercise 0: 密閉された実験室（The Sealed Laboratory）
- V. Exercise 1: 神託（The Oracle）
- VI. Exercise 2: 蒸留器（The Alembic）
- VII. Exercise 3: 蒸留と変成（Distillation and Transmutation）
- VIII. Exercise 4: 爆発を避けよ（Avoid the Explosion）
- IX. 提出方法

---

## 第 I 章　はじめに

錬金術師の実験室へようこそ、若き見習いよ！

中世の錬金術師たちは、卑金属を金に変えようとしました。現代の Python 錬金術師であるあなたは、散らばったコードを、整理された再利用可能な「魔法の調合式」に変える方法を学びます。古の錬金術師が魔術書（グリモワール）を章や節に分けて整理していたように、Python のコードもモジュールとパッケージに整理しなければなりません。

しかし、いきなり魔術書から始める錬金術師はいません。最初に必要なのは実験室そのものです。外の世界から切り離された作業場であれば、実験に失敗しても、その被害は実験室の壁の内側だけで済みます。次に、外から持ち込む試薬。そして、誰でも読めるページに秘密が書かれないようにするための印章（シジル）です。

それがそろって初めて、調合式を書くことができます。そして、本当の謎が始まるのはそこからです。

- `__init__.py` の使い方：ただのフォルダを魔法のパッケージに変える入り口
- パッケージが外に公開するもの、隠しておくものを正確に選ぶこと
- 離れたモジュールから、離れたモジュールのコードを呼び出すこと
- 絶対 import と相対 import の使い分け
- 循環依存を避けること

このコーデックスでは、実験室全体を次の順番で作り上げます：密閉された作業場、試薬の調達、秘密の印章、そして最後に魔術書そのもの。

> ツールを「動かす」ことだけでなく、「どう動いているか」を理解することに集中してください。真の錬金術師は、変成のプロセスの一歩一歩を理解しているものです！

---

## 第 II 章　AI に関する指示

### ● 背景

学習の過程で、AI はさまざまな作業の助けになります。AI ツールのいろいろな機能や、それが自分の作業をどう支えてくれるのかを、時間をかけて試してみてください。ただし、常に注意深く使い、結果を批判的に評価してください。コードであれ、ドキュメントであれ、アイデアや技術的な説明であれ、自分の質問がきちんと組み立てられていたか、生成された内容が正確かどうかを完全に確信することはできません。ミスや見落としを防ぐうえで、仲間（ピア）は貴重な存在です。

### ● 主なメッセージ

- ☛ 繰り返しの作業や面倒な作業を減らすために AI を使いましょう。
- ☛ 将来のキャリアに役立つプロンプトのスキルを、コーディングとそれ以外の両方で身につけましょう。
- ☛ AI システムの仕組みを学び、よくあるリスク、バイアス、倫理的な問題を予測・回避できるようにしましょう。
- ☛ 仲間と一緒に取り組むことで、技術スキルとパワースキル（対人スキルなど）の両方を伸ばし続けましょう。
- ☛ AI が生成した内容は、自分が完全に理解し、責任を持てるものだけを使いましょう。

### ● 学習者のルール

- AI ツールを試し、その仕組みを理解する時間を取りましょう。そうすることで、倫理的に使い、潜在的なバイアスを減らすことができます。
- プロンプトを書く前に、自分の問題についてよく考えましょう。そうすることで、正確な用語を使った、より明確で詳しく、的を射たプロンプトが書けるようになります。
- AI が生成したものは何であれ、体系的に確認し、見直し、疑い、テストする習慣をつけましょう。
- 常にピアレビューを求めましょう。自分だけの確認に頼らないでください。

### ● このフェーズで身につくこと

- 汎用的なプロンプトスキルと、特定分野向けのプロンプトスキルの両方を伸ばす。
- AI ツールを効果的に使い、生産性を高める。
- 計算論的思考、問題解決力、適応力、協調性をさらに強化する。

### ● コメントと例

- 試験や評価など、本当の理解を示さなければならない場面に定期的に出会います。準備をしておき、技術スキルと対人スキルの両方を伸ばし続けてください。
- 自分の考えを説明したり、仲間と議論したりすると、理解の穴が見つかることがよくあります。ピアラーニングを優先してください。
- AI ツールはあなた固有の状況を知らないことが多く、一般的な回答になりがちです。同じ環境にいる仲間のほうが、より状況に合った正確な意見をくれます。
- AI は「最もありそうな答え」を生成する傾向がありますが、仲間は別の視点や大切なニュアンスを示してくれます。品質チェックの場として仲間を頼りましょう。

✓ **良い例:**
AI に「ソート関数をどうテストすればいい？」と聞く。いくつかアイデアが返ってくる。それを試してみて、結果を仲間と一緒に見直す。二人でやり方を改善していく。

✗ **悪い例:**
AI に関数をまるごと書かせて、プロジェクトにコピペする。ピア評価のときに、それが何をしているのか、なぜそうなっているのかを説明できない。信用を失い、プロジェクトも不合格になる。

✓ **良い例:**
パーサーの設計を AI に手伝ってもらう。その後、仲間とロジックを一つずつ確認する。二人でバグを 2 つ見つけ、一緒に書き直す。より良く、よりきれいになり、完全に理解できたコードになる。

✗ **悪い例:**
プロジェクトの重要な部分のコードを Copilot に生成させる。コンパイルは通るが、パイプをどう処理しているのか説明できない。評価のときに説明できず、プロジェクトは不合格になる。

---

## 第 III 章　共通の指示

- プロジェクトは Python 3.10 以降で書くこと。
- プロジェクトは flake8 のコーディング規約に従うこと。
- すべてのコードに十分な型アノテーションをつけること。mypy でチェックすること。
- 標準のクラスとコレクション（int, str, list, dict など）およびそのメソッドはすべて使用可。
- 組み込み関数はすべて使用可。ただし `eval()` と `exec()` は除く。
- 各 Exercise では、それぞれ使用してよい import が指定されています。それを守ってください。それも課題の一部です。
- このプロジェクトのどこであっても、`sys.path` を変更することは禁止です。

> Exercise 0 と 1 では外部ライブラリをインストールして使います。それこそがこの 2 つの課題で学ぶ内容だからです。Exercise 2〜4 はその逆で、import してよいのは自分で作ったモジュールとファイルだけです。各 Exercise のヘッダーをよく読んでください。

> Exercise 2〜4 では、関数はすべてシンプルにして、文字列を返すようにしてください。複雑なロジックではなく、import の概念に集中してください。

このプロジェクトでは、5 つの Exercise を通して 1 つの実験室を作り上げます。Exercise 0 と 1 はそれぞれ自分のフォルダの中で完結します。Exercise 2、3、4 はリポジトリのルートに 1 つのパッケージツリーを育てていくもので、各 Exercise が前の Exercise で作ったものに追加していきます。プロジェクトの最後には、ツリーは次のようになっているはずです。

```
.
|-- ex0
|   |-- construct.py
|   |-- loading.py
|   |-- pyproject.toml
|   `-- requirements.txt
|-- ex1
|   |-- .env.example
|   |-- .gitignore
|   |-- oracle.py
|   `-- requirements.txt
|-- alchemy
|   |-- __init__.py
|   |-- elements.py
|   |-- potions.py
|   |-- transmutation
|   |   |-- __init__.py
|   |   `-- recipes.py
|   `-- grimoire
|       |-- __init__.py
|       |-- dark_spellbook.py
|       |-- dark_validator.py
|       |-- light_spellbook.py
|       `-- light_validator.py
|-- elements.py
|-- ft_alembic_0.py
|-- ft_alembic_1.py
|-- ft_distillation_0.py
|-- ft_transmutation_0.py
|-- ft_kaboom_0.py
`-- ft_kaboom_1.py
```

---

## 第 IV 章　Exercise 0: 密閉された実験室（The Sealed Laboratory）

| 項目 | 内容 |
|---|---|
| Exercise | 0（ex0） |
| ディレクトリ | `ex0/` |
| 提出ファイル | `construct.py`, `loading.py`, `requirements.txt`, `pyproject.toml` |
| 使用可 | `os`, `sys`, `site`, `importlib`, `pandas`, `numpy` |

> 「実験室とは、外の世界が届かない部屋のことでなくて何であろうか？」

見習いが何かを混ぜることを許される前に、まず実験室を密閉しなければなりません。つまり、実験に失敗しても台無しになるのはその実験だけ、という隔離された空間です。Python において、その密閉された部屋が **仮想環境** です。密閉が済めば、見習いはようやく、自分が持っている他のすべてを汚染することなく、外の世界から試薬を持ち込めるようになります。それが **依存関係の管理** です。

どちらか片方だけでは役に立たないため、この最初の Exercise では準備の両方を扱います。

### Part 1: 部屋を密閉する

`ex0/construct.py` というプログラムを作成してください。このプログラムは次のことを行います。

- 仮想環境の中で実行されているかどうかを検出する
- 現在の Python 環境についての情報を表示する
- 仮想環境が検出されなかった場合、仮想環境の作成方法と有効化（activate）の方法を案内する
- グローバル環境と仮想環境とで、パッケージの置き場所がどう違うかを示す

> プログラムは仮想環境の内側でも外側でも動作し、それぞれで明確に異なる出力をしなければなりません。

**仮想環境の外でのテスト:**

```
$> python3 ex0/construct.py
# 仮想環境がないことを検出し、案内を表示するはず
```

**仮想環境を作成してのテスト:**

```
$> python3 -m venv lab_env
$> source lab_env/bin/activate
(lab_env) $> python3 ex0/construct.py
# 仮想環境を検出し、詳細を表示するはず
```

> 仮想環境そのものをリポジトリに提出しないでください。レビューの際、必要であれば新しい仮想環境をその場で作れるようにしておく必要があります。

**期待される出力（密閉された実験室の外）:**

```
$> python3 ex0/construct.py
LABORATORY STATUS: You are working in the open
Current Python: /usr/bin/python3.11
Virtual Environment: None detected
WARNING: You are in the global environment!
Every reagent you install here leaks into the whole system.
To seal the laboratory, run:
python3 -m venv lab_env
source lab_env/bin/activate # On Unix
lab_env\Scripts\activate # On Windows
Then run this program again.
```

**期待される出力（密閉された実験室の中）:**

```
$> python3 ex0/construct.py
LABORATORY STATUS: The laboratory is sealed
Current Python: /path/to/lab_env/bin/python
Virtual Environment: lab_env
Environment Path: /path/to/lab_env
SUCCESS: You are working in an isolated environment!
Safe to install reagents without affecting
the global system.
Reagent installation path:
/path/to/lab_env/lib/python3.11/site-packages
```

### Part 2: 試薬をそろえる

> 「試薬が要る。大量の試薬が。」

密閉された実験室も、空っぽのままでは役に立ちません。ここで試薬を持ち込み、他の錬金術師があなたの実験室をそのまま再現できるよう、きちんと宣言してください。これを、この道の 2 つの道具である **pip** と **Poetry** の両方で行います。

`ex0/loading.py` というプログラムを作成してください。このプログラムは次のことを行います。

- いくつかの外部試薬（pandas や numpy などのライブラリ）を、`ex0/requirements.txt`（pip 用）と `ex0/pyproject.toml`（Poetry 用）の両方に宣言する。
- 宣言した各試薬を import し、インストールされているバージョンを表示する。
- pip と Poetry の依存関係管理の違いを、出力の中で示す。

> プログラムは、どの試薬が利用可能かを検出し、足りないものがあれば、pip と Poetry 両方のインストールコマンドを含む分かりやすいメッセージを表示しなければなりません。クラッシュしてはいけません。

**試薬をインストールしていない状態でのテスト:**

```
$> python3 ex0/loading.py
# 不足している依存関係と、pip と Poetry でのインストール方法を表示するはず
```

**pip でのインストール:**

```
$> pip install -r ex0/requirements.txt
$> python3 ex0/loading.py
# インストールされた試薬のバージョンを一覧表示するはず
```

**Poetry でのインストール:**

```
$> poetry install
$> poetry run python ex0/loading.py
# Poetry 環境の中で、同じバージョンを一覧表示するはず
```

**期待される動作:**

```
$> python3 ex0/loading.py
REAGENT STATUS: Loading reagents...
Checking dependencies:
[OK] pandas (2.1.0) - Data manipulation ready
[OK] numpy (1.25.0) - Numerical computation ready
pip vs Poetry:
requirements.txt declares what to install; pip resolves it at install time.
pyproject.toml declares the same constraints, and Poetry pins the resolved
versions in poetry.lock so every install is identical.
All reagents present and accounted for.
```

（参考訳：「requirements.txt は何をインストールするかを宣言し、pip はインストール時にそれを解決する。pyproject.toml は同じ制約を宣言し、Poetry は解決したバージョンを poetry.lock に固定するので、毎回同一のインストールになる。」）

> **考えてみよう:** 仮想環境は実際には何を隔離していて、何を隔離していないのでしょうか？ また、単純な `requirements.txt` ではなく、あえて Poetry を選ぶのはどんなときでしょうか？

---

## 第 V 章　Exercise 1: 神託（The Oracle）

| 項目 | 内容 |
|---|---|
| Exercise | 1（ex1） |
| ディレクトリ | `ex1/` |
| 提出ファイル | `oracle.py`, `requirements.txt`, `.env.example`, `.gitignore` |
| 使用可 | `os`, `sys`, `python-dotenv`, ファイル操作 |

> 「汝自身を知れ。」そして何より、自分の魔術書が決して口に出してはならないことを知れ。

神託（オラクル）はすべてを知っています。実験室全体の設定を読めるからです。現実の世界でも、プログラムは機密性の高い情報にアクセスする必要があります。データベースの認証情報、API キー、エンドポイントなどです。そうした情報を魔術書のページに直接書いてしまうと、うっかり `git push` するだけで誰にでも見られてしまいます。

あなたの課題は、**環境変数** と `.env` ファイルに基づく設定の仕組みを作ることです。そうすれば、秘密は実験室の「隣」に置かれ、調合式の「中」には決して入りません。

> `.env` ファイルから環境変数を読み込むには、`python-dotenv` ライブラリを使ってください。目的は `.env` ファイルが設定にどう使われるかを学ぶことであり、自分でパーサーを書くことではありません。

### ミッション

`ex1/oracle.py` というプログラムを作成してください。このプログラムは次のことを行います。

- 環境変数から設定を読み込む
- 開発用の設定には `.env` ファイルを使う
- 開発（development）の設定と本番（production）の設定とで、異なる動作をする
- 設定が不足している場合でも、クラッシュせずに適切に処理する

> 開発と本番の違いをどう示すかは自由に決めてかまいません。ただし、プログラムをテストしたときに、その違いが出力に表れていなければなりません。

### 設定

プログラムは次の設定変数を扱う必要があります。

- `MATRIX_MODE` - "development" または "production"
- `DATABASE_URL` - データ保存先への接続文字列
- `API_KEY` - 外部サービス用の秘密鍵
- `LOG_LEVEL` - ログの詳細度
- `ZION_ENDPOINT` - リモートネットワークの URL

> **本物の秘密をバージョン管理にコミットしてはいけません！** `.env` ファイルは `ex1/.gitignore` に記載されていなければならず、その理由を説明できる必要があります。

**設定なしでのテスト:**

```
$> python3 ex1/oracle.py
# デフォルト値を表示し、設定が不足していることを警告するはず
```

**`.env` ファイルを使う場合:**

```
$> cp ex1/.env.example ex1/.env
$> # ex1/.env を自分の値で編集する
$> python3 ex1/oracle.py
# .env ファイルから設定を読み込むはず
```

**環境変数で上書きする場合:**

```
$> MATRIX_MODE=production API_KEY=secret123 python3 ex1/oracle.py
# .env ファイルよりも環境変数を優先するはず
```

**期待される出力の例:**

```
$> python3 ex1/oracle.py
ORACLE STATUS: Consulting the configuration...
Configuration loaded:
Mode: development
Database: Connected to local instance
API Access: Authenticated
Log Level: DEBUG
Remote Network: Online
Configuration security check:
[OK] No hardcoded secrets detected
[OK] .env file properly ignored by git
[OK] Production overrides available
The Oracle sees all configurations.
```

> **考えてみよう:** 秘密を置く場所として、ソースコード内の定数よりも環境変数のほうが良いのはなぜでしょうか？ それでもまだ安全とは言えない点は何でしょうか？

---

## 第 VI 章　Exercise 2: 蒸留器（The Alembic）

| 項目 | 内容 |
|---|---|
| Exercise | 2（alembic） |
| 提出ファイル | `elements.py`, `alchemy/__init__.py`, `alchemy/elements.py`, `ft_alembic_0.py`, `ft_alembic_1.py` |
| 使用可 | 組み込み機能（builtins）、標準の型、およびこのプロジェクトで自分が作ったモジュールのみ |

実験室は密閉され、試薬もそろい、設定も済みました。いよいよ調合式を書く時間です。

どの錬金術師も、まずは蒸留器（アランビック）に入れるシンプルな材料から始めます。ただし、材料の中には手の届くところにあるものもあれば、戸棚の奥深くにしまわれているものもあります。この Exercise では、それぞれの材料に手を伸ばすための import の仕組みと、パッケージが外の世界に何を見せるかを決める「入り口」について学びます。

まず、実験室の構成部品を作りましょう。

**`elements.py`（リポジトリのルート）** には次のものを入れます。

- 文字列 "Fire element created" を返すだけの関数 `create_fire()`
- 文字列 "Water element created" を返すだけの関数 `create_water()`

**`alchemy/elements.py`** には次のものを入れます。

- 文字列 "Earth element created" を返すだけの関数 `create_earth()`
- 文字列 "Air element created" を返すだけの関数 `create_air()`

**`alchemy/__init__.py`** には次のものを入れます。

- `create_air` を `alchemy` パッケージのインターフェースから公開するために必要なもの。ただし、`create_earth` を公開するものは何も入れないこと。`ft_alembic_1.py` を参照してください。

次に、2 つのスクリプトでこの構成をテストします。それぞれ異なる方法で材料に手を伸ばします。

- **`ft_alembic_0.py`** は、`import ...` の形を使ってルートの `elements.py` にアクセスし、火（fire）を生成します。
- **`ft_alembic_1.py`** は、`import alchemy` を使ってパッケージのインターフェース経由でアクセスし、空気（air）を生成します。その後、同じインターフェース経由で `create_earth()` を呼び出そうとします。これは失敗しなければなりません。`alchemy/elements.py` にはその関数がちゃんと定義されているにもかかわらず、です。例外はキャッチしてもしなくてもかまいません。これは学習目的のためだけのものです。ここでは mypy のエラーが出ることが想定されていますが、それは意図的なものです。

> `__init__.py` ファイルで flake8 や mypy のエラーが出ることがあります。その場合は、一般的な慣習に従って対処してください。

**例:**

```
$> python3 ft_alembic_0.py
=== Alembic 0 ===
Using: 'import ...' structure to access elements.py
Testing create_fire: Fire element created

$> python3 ft_alembic_1.py
=== Alembic 1 ===
Accessing the alchemy module using 'import alchemy'
Testing create_air: Air element created
Now show that not all functions can be reached
This will raise an exception!
Testing the hidden create_earth: Traceback (most recent call last):
  File "/tmp/Python/module-05-bis/ft_alembic_1.py", line 12, in <module>
    print(f"{alchemy.create_earth()}")
             ^^^^^^^^^^^^^^^^^^^^
AttributeError: module 'alchemy' has no attribute 'create_earth'. Did you mean: 'create_air'?
```

> **考えてみよう:** `alchemy/elements.py` には `create_earth` が定義されているのに、`ft_alembic_1.py` は `import alchemy` 経由ではそれにたどり着けません。何も隠されておらず、何も private にはされていません。では、`__init__.py` は正確には何を変えたのでしょうか？

---

## 第 VII 章　Exercise 3: 蒸留と変成（Distillation and Transmutation）

| 項目 | 内容 |
|---|---|
| Exercise | 3（transmutation） |
| 提出ファイル | `alchemy/potions.py`, パッケージとしての `alchemy/transmutation/`, `ft_distillation_0.py`, `ft_transmutation_0.py` |
| 使用可 | 組み込み機能（builtins）、標準の型、およびこのプロジェクトで自分が作ったモジュールのみ |

入れ子になった import の技を身につけましょう。離れたファイルから離れたコードを呼び出し、モジュールをまたぎ、サブパッケージの中まで降りていきます。

### 蒸留（Distillation）

実験室の構成に、新しい部品を追加します。

**`alchemy/potions.py`** には次のものを入れます。

- 文字列 "Healing potion brewed with '[生成された earth 元素]' and '[生成された air 元素]'" を返す関数 `healing_potion()`
- 文字列 "Strength potion brewed with '[生成された fire 元素]' and '[生成された water 元素]'" を返す関数 `strength_potion()`
- 4 つの基本元素にたどり着くために必要なその他のもの。そのうち 2 つはパッケージの外にあることに注意してください。

この新しい調合式を、1 つのスクリプトで確認します。

- **`ft_distillation_0.py`** は、`from ... import ...` の形を使って `alchemy/potions.py` に直接アクセスし、回復のポーション（healing）と力のポーション（strength）の両方を調合します。

**例:**

```
$> python3 ft_distillation_0.py
=== Distillation 0 ===
Direct access to alchemy/potions.py
Testing strength_potion: Strength potion brewed with 'Fire element created' and 'Water element created'
Testing healing_potion: Healing potion brewed with 'Earth element created' and 'Air element created'
```

### 大いなる変成（The Great Transmutation）

さらに一段深く、サブパッケージの中へ進みましょう。そして、絶対 import と相対 import をめぐる古来の論争に決着をつけます。

**`alchemy/transmutation/recipes.py`** には次のものを入れます。

- 文字列 "Recipe transmuting Lead to Gold: brew '[生成された air]' and '[生成された strength potion]' mixed with '[生成された fire]'" を返す関数 `lead_to_gold()`
- 少なくとも 1 つの絶対 import と、1 つの相対 import

このレシピにたどり着くスクリプトを 1 つ作成します。

- **`ft_transmutation_0.py`** は、`import ...` の形を使って `alchemy/transmutation/recipes.py` に直接アクセスし、鉛を金に変成します。

**例:**

```
$> python3 ft_transmutation_0.py
=== Transmutation 0 ===
Using file alchemy/transmutation/recipes.py directly
Testing lead to gold: Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
```

> **考えてみよう:** 錬金術師は、どんなときに絶対パスの道筋を使い、どんなときに相対パスの道筋を使うべきでしょうか？

---

## 第 VIII 章　Exercise 4: 爆発を避けよ（Avoid the Explosion）

| 項目 | 内容 |
|---|---|
| Exercise | 4（grimoire） |
| 提出ファイル | パッケージとしての `alchemy/grimoire/`, `ft_kaboom_0.py`, `ft_kaboom_1.py` |
| 使用可 | 組み込み機能（builtins）、標準の型、およびこのプロジェクトで自分が作ったモジュールのみ |

最後の謎であり、実験室を破壊する謎、それが **循環依存** です。2 つのモジュールが互いを呼び出そうとして、終わりのないループに陥ったときに起こります。

同じ機能を 2 回書きます。1 回目は動くように、2 回目は爆発するように。ポイントは、この 2 つの違いが「構文の 1 行の違い」ではなく「1 つの設計判断の違い」だということです。

### 生き残る「光の魔術書」

**`alchemy/grimoire/light_spellbook.py`** には次のものを入れます。

- 光の魔法で使ってよい材料のリスト "earth", "air", "fire", "water" を返す関数 `light_spell_allowed_ingredients()`
- 呪文が記録されたか却下されたかを述べる文字列を返す関数 `light_spell_record(spell_name: str, ingredients: str)`。その判定は、次に示すバリデータによって決まります。

**`alchemy/grimoire/light_validator.py`** には次のものを入れます。

- 材料と、"VALID" または "INVALID" のキーワードを含む文字列を返す関数 `validate_ingredients(ingredients: str)`。材料の中に、spellbook が許可している材料が少なくとも 1 つ含まれていれば有効（大文字・小文字は区別しない）です。

問題の構造に注目してください。spellbook は判定のために validator を必要とし、validator は何が許可されているかを知るために spellbook を必要とします。それぞれのファイルが互いを必要としているのです。これを爆発させない方法はいくつかあります。1 つを選び、評価のときには他の方法についても説明できるようにしておいてください。

### 生き残らない「闇の魔術書」

次に、闇版として `dark_spellbook.py` と `dark_validator.py` を書きます。関数名には `dark_` という接頭辞をつけ、材料は闇の材料 "bats"（コウモリ）, "frogs"（カエル）, "arsenic"（ヒ素）, "eyeball"（目玉）を使います。

今回は、相互依存を素朴なやり方で、両方のファイルの先頭に書き、壊れたままにしておきます。このペアは失敗を実演するためのものなので、本当に失敗しなければなりません。

> 光のファイルをコピーして関数名を変えるだけ、ということはしないでください。闇のペアは意図を持って書き、「import の循環」こそが自分が選んで変えた部分になるようにしてください。その対比こそが、この Exercise のすべてです。

最後に、いくつかの呪文をテストします。

- **`ft_kaboom_0.py`** は grimoire パッケージにアクセスし、光の呪文を問題なく記録します。
- **`ft_kaboom_1.py`** は `dark_spellbook.py` に直接アクセスし、闇の呪文を記録しようとします。これは失敗して例外を発生させなければなりません。それは、あなたの実験室がたった今爆発したことを示しています。例外はキャッチしてもしなくてもかまいません。これは学習目的のためだけのものです。

**例:**

```
$> python3 ft_kaboom_0.py
=== Kaboom 0 ===
Using grimoire module directly
Testing record light spell: Spell recorded: Fantasy (Earth, wind and fire - VALID)

$> python3 ft_kaboom_1.py
=== Kaboom 1 ===
Access to alchemy/grimoire/dark_spellbook.py directly
Test import now - THIS WILL RAISE AN UNCAUGHT EXCEPTION
Traceback (most recent call last):
  File "/tmp/Python/module-05-bis/ft_kaboom_1.py", line 7, in <module>
    from alchemy.grimoire.dark_spellbook import dark_spell_record
  File "/tmp/Python/module-05-bis/alchemy/grimoire/dark_spellbook.py", line 2, in <module>
    from .dark_validator import validate_ingredients
  File "/tmp/Python/module-05-bis/alchemy/grimoire/dark_validator.py", line 2, in <module>
    from .dark_spellbook import dark_spell_allowed_ingredients
ImportError: cannot import name 'dark_spell_allowed_ingredients' from partially initialized module 'alchemy.grimoire.dark_spellbook' (most likely due to a circular import) (/tmp/Python/module-05-bis/alchemy/grimoire/dark_spellbook.py)
```

> **考えてみよう:** どちらの魔術書も、互いを必要とする 2 つのファイルからできています。それなのに、爆発するのが片方だけなのはなぜでしょうか？

---

## 第 IX 章　提出方法

いつもどおり、Git リポジトリに課題を提出してください。ディフェンス（評価）の際に評価されるのは、リポジトリ内の成果物だけです。

指定されたファイルツリーをリポジトリのルートに配置してください。仮想環境や `.env` ファイルは提出しないでください。

> 評価の際には、次のことを求められる可能性があります：新しい実験室（仮想環境）をゼロから密閉すること、どれかの import の仕組みを説明すること、パッケージが公開するものを変更すること、循環依存をわざと壊してから直すこと。実装だけでなく、その謎を理解しておいてください。
