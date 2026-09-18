# Data Quest
## Python コレクションを極める

*概要：データエンジニアとしてデジタルの世界を旅しよう！ ゲームデータを構築・処理しながら、Python の強力なデータ構造をマスターする。*

*バージョン：3.0*

---

## 目次

- I 　序文
- II 　AI に関する指示
- III 　はじめに
- IV 　共通の指示
  - IV.1 　一般ルール
  - IV.2 　追加ガイドライン
- V 　Exercise 0: Command Quest
- VI 　Exercise 1: Score Cruncher
- VII 　Exercise 2: Position Tracker
- VIII 　Exercise 3: Achievement Hunter
- IX 　Exercise 4: Inventory Master
- X 　Exercise 5: Stream Wizard
- XI 　Exercise 6: Data Alchemist
- XII 　提出と評価

---

## Chapter I　序文

Twitter の急成長期、スケーリングとは単にサーバーを増やすことではなかった。規模が大きくなった途端に効いてくる、小さな判断を修正することだった。何度も現れたパターンのひとつが、シンプルな逐次データ構造（リストや配列など）の使用である。簡単で、トラフィックが少ないうちはまったく問題なかったからだ。やがてユーザー数が爆発的に増えた。かつてはマイクロ秒で済んでいた「これはもう存在するか？」という操作が毎秒何百万回も実行されるようになり、静かにパフォーマンスのボトルネックへと変わっていった。論理的には何も間違っていなかった。コードはきれいで正しかった。しかし、誤ったコンテナの選択が線形時間を本番環境の頭痛の種に変えてしまったのだ。ハッシュベースの構造に置き換えると、多くの場合、問題はほとんど魔法のように解決した。大規模な環境では「データ構造こそがアルゴリズムである」ことを思い出させてくれる好例だ。

---

## Chapter II　AI に関する指示

### ● 背景

学習の過程で、AI はさまざまなタスクを手助けしてくれる。AI ツールの多様な機能や、それが自分の作業をどう支えてくれるかを時間をかけて探ってみよう。ただし、常に慎重に向き合い、結果を批判的に評価すること。コードであれ、ドキュメントであれ、アイデアであれ、技術的な説明であれ、質問が適切に組み立てられていたか、生成された内容が正確かを完全に確信することはできない。仲間（ピア）は、ミスや見落としを防ぐための貴重な存在である。

### ● 主なメッセージ

- ☛ 反復的・退屈な作業を減らすために AI を使おう。
- ☛ 将来のキャリアに役立つプロンプトのスキルを、コーディング・非コーディングの両面で伸ばそう。
- ☛ AI システムの仕組みを学び、よくあるリスク・バイアス・倫理的問題を予測・回避できるようにしよう。
- ☛ 仲間と協力しながら、技術スキルとパワースキルの両方を磨き続けよう。
- ☛ 完全に理解し、責任を持てる AI 生成コンテンツだけを使おう。

### ● 学習者のルール

- AI ツールを探求し、その仕組みを理解する時間を取ること。そうすれば倫理的に使い、潜在的なバイアスを減らすことができる。
- プロンプトを書く前に問題についてよく考えること。そうすることで、正確な語彙を使った、より明確で詳細かつ的確なプロンプトが書けるようになる。
- AI が生成したものは何であれ、体系的に確認し、レビューし、疑い、テストする習慣をつけること。
- 常にピアレビューを求めること。自分だけの検証に頼らないこと。

### ● このフェーズの到達目標

- 汎用的なプロンプトスキルと、領域特化のプロンプトスキルの両方を身につける。
- AI ツールを効果的に使って生産性を高める。
- 計算論的思考、問題解決力、適応力、協働力を引き続き強化する。

### ● コメントと例

- 試験や評価など、本当の理解を示さなければならない場面に定期的に出くわすだろう。準備を怠らず、技術スキルと対人スキルの両方を磨き続けよう。
- 自分の考えを説明し、仲間と議論することで、理解の抜けが見えてくることが多い。ピアラーニングを優先しよう。
- AI ツールはあなた固有の文脈を知らないことが多く、一般的な回答をしがちだ。同じ環境を共有する仲間のほうが、より的確で正確な知見を与えてくれる。
- AI は最もありそうな答えを生成する傾向があるが、仲間は別の視点や貴重なニュアンスを提供してくれる。品質のチェックポイントとして仲間を頼ろう。

**✓ 良い例：**
> AI に「ソート関数はどうテストすればいい？」と聞く。いくつかのアイデアが返ってくる。それを試し、結果を仲間とレビューする。一緒にアプローチを改善する。

**✗ 悪い例：**
> AI に関数をまるごと書かせ、それをプロジェクトにコピペする。ピア評価の際、それが何をしているのか、なぜそうなのかを説明できない。信頼を失い、プロジェクトも不合格になる。

**✓ 良い例：**
> AI を使ってパーサーの設計を手伝ってもらう。その後、仲間とロジックを一つずつ確認する。バグを2つ見つけ、一緒に書き直す。より良く、よりきれいで、完全に理解できたものになる。

**✗ 悪い例：**
> プロジェクトの重要な部分のコードを Copilot に生成させる。コンパイルは通るが、パイプをどう扱っているのか説明できない。評価の場で正当性を説明できず、プロジェクトは不合格になる。

---

## Chapter III　はじめに

おかえり、データエンジニア。ようこそデジタルの世界へ！

Python の基礎を巡る旅は、あなたに十分な準備をさせてくれた。デジタルガーデンを支える基本構文をマスターし、現実世界のシステムをモデル化する堅牢なクラス階層を築き、優雅な例外処理で予期せぬ事態に対処する方法を学んだ。いよいよ、データエンジニアリングの核心、**コレクションとデータ構造**に挑む準備が整った。これらをゲームの環境の中で探求していく。

想像してみてほしい。1980年、パックマンのゲーム状態のすべて――すべてのドット、ゴーストの位置、スコア――はわずか 16KB の RAM に収まっていた。プログラマーたちは効率の魔術師でなければならなかったのだ！ 彼らは、データを整理することが単にメモリを節約するためだけではなく、ゲームの魔法を解き放つためのものだと気づいた。時は流れて現代、Fortnite は 1,000 万人以上の同時接続プレイヤーを処理し、各プレイヤーが毎秒何千ものデータポイントを生成している。原理は同じ、遊び場が大きくなっただけだ！

Python のコレクション型はさまざまな用途のために設計されており、それぞれ固有の特徴を持つ。**リスト**（順序あり・インデックス付き・拡張可能）、**タプル**（順序あり・イミュータブル・ハッシュ可能）、**セット**（一意な要素の順序なしコレクション）、そして**辞書**（キーと値のペア）だ。

これらに加えて、**ジェネレータ**と**内包表記**が、強力な構文と振る舞いをもたらしてくれる。

このクエストでは、ゲーム分析プラットフォームを支えるコンポーネントを構築する。各エクササイズで新しいデータ型が解放され、最後にはデータエンジニアのように Python のコレクションを使いこなせるようになっているだろう！

> ℹ️ このプロジェクト以降、エクササイズで正式に導入された時点で、その新しい Python データ構造と、それに関連するすべてのクラスメソッドを使用できるようになる。

---

## Chapter IV　共通の指示

### IV.1 一般ルール

- プロジェクトは **Python 3.10 以降**で書くこと。
- プロジェクトは **flake8** のコーディング規約に準拠すること。
- すべての関数とメソッドに型ヒントを付けること。`mypy` で確認すること。
- 関数はクラッシュを避けるため、例外を適切に処理すること。
- このプロジェクトではコマンドライン引数にアクセスする必要がある。これは *import* の仕組みを通して **sys** モジュールを使うことで行う。import については今後のプロジェクトでより詳しく扱う。
- ファイル I/O 操作は禁止。すべてのデータはメモリ内、またはコマンドライン引数を通して処理すること。
- コレクションの使用パターンを明確に示すことに注力すること。
- 各データ構造について、基本的な操作と高度なテクニックの両方を示すこと。

> ℹ️ 以下の標準型は、関連するすべてのメソッドおよびコンストラクタとともに使用が許可されている：str, int, float。

### IV.2 追加ガイドライン

- 割り当てられた Git リポジトリに作業を提出すること。
- 評価対象となるのは、このリポジトリ内のコンテンツのみである。

---

## Chapter V　Exercise 0: Command Quest

| Exercise 0 | ft_command_quest |
|---|---|
| ディレクトリ | `ex0/` |
| 提出ファイル | `ft_command_quest.py` |
| 使用許可 | `import sys, sys.argv, len(), print()` |

**ようこそ、データアドベンチャラー！** すべての壮大なクエストは、自分の道具を理解することから始まる。デジタルの世界では、プログラムは外の世界から指示を受け取る必要がある。最初のミッションは、プログラムがユーザーからどうやってメッセージを受け取るのかを発見することだ！

いよいよ*リスト*の登場だ。自分でリストを作る前に、すでに存在するリストを操作してみよう。それが `sys` モジュールから利用できるコマンドライン引数である。構造は C 言語と似ていて、文字列の配列だ。リストの要素にアクセスし、操作する方法を探ってみよう。

コマンドライン引数として受け取ったデータを表示するシンプルなスクリプトを作成すること。以下の例を真似すること。

```
$> python3 ft_command_quest.py
=== Command Quest ===
Program name: ft_command_quest.py
No arguments provided!
Total arguments: 1

$> python3 ft_command_quest.py hello world 42
=== Command Quest ===
Program name: ft_command_quest.py
Arguments received: 3
Argument 1: hello
Argument 2: world
Argument 3: 42
Total arguments: 4

$> python3 ft_command_quest.py "Data Quest"
=== Command Quest ===
Program name: ft_command_quest.py
Arguments received: 1
Argument 1: Data Quest
Total arguments: 2
```

> 💡 スクリプトの先頭で `import sys` とするだけで、`sys.argv` リストにアクセスできる。

> ℹ️ 引数と一緒にプログラム名を再び表示しないようにする方法は複数ある。評価の際に別の解法について議論できるよう準備しておくこと。

---

## Chapter VI　Exercise 1: Score Cruncher

| Exercise 1 | ft_score_analytics |
|---|---|
| ディレクトリ | `ex1/` |
| 提出ファイル | `ft_score_analytics.py` |
| 使用許可 | `import sys, sys.argv, len(), sum(), max(), min(), print()` |

**ミッション概要**：コマンドでのやり取りをマスターしたら、次はデータのクリーンアップだ！ プログラムにコマンドを送るユーザーは人間なので、ミスをすることがある。

このエクササイズでは、スコアを格納するために*リスト*を、不正な入力（例：ユーザーが数値でない値を渡した場合）を適切に処理するために try/except ブロックを使う必要がある。

ゲームのスコアをコマンドライン引数として受け取る。以下を行うこと：

- コマンドライン引数を処理する
- さまざまなエラーケース（引数なし、数値でない値）を適切なメッセージとともに処理する
- スコアを格納・整理するための新しい*リスト*を作成する
- ゲームプレイヤーが喜びそうな基本統計（件数、合計、平均、最大、最小、範囲）を計算する
- ゲーム仲間に自慢できるくらいカッコいい出力にする（今回も例を真似してよい）
- コマンドラインで有効な入力と無効な入力の両方が与えられた場合、無効なものを破棄し、残った有効な入力で処理を続ける。ただし有効な入力が一つも残らない場合を除く。

```
$> python3 ft_score_analytics.py 1500 2300 1800 2100 1950
=== Player Score Analytics ===
Scores processed: [1500, 2300, 1800, 2100, 1950]
Total players: 5
Total score: 9650
Average score: 1930.0
High score: 2300
Low score: 1500
Score range: 800

$> python3 ft_score_analytics.py
=== Player Score Analytics ===
No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...

$> python3 ft_score_analytics.py ab ac
=== Player Score Analytics ===
Invalid parameter: 'ab'
Invalid parameter: 'ac'
No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...
```

---

## Chapter VII　Exercise 2: Position Tracker

| Exercise 2 | ft_coordinate_system |
|---|---|
| ディレクトリ | `ex2/` |
| 提出ファイル | `ft_coordinate_system.py` |
| 使用許可 | `import math, math.sqrt(), input(), round(), print()` |

**レベルアップ！** 3D 座標をマスターする時が来た！ 3D の世界で特定の場所にテレポートするゲームを覚えているだろうか？ あるいは 3D 空間の 2 点間の距離を求める必要があったときのことを？ まさにそれを作るのだ！

このエクササイズでは、3D 座標 (x, y, z) を格納するために*タプル*を使う必要がある。

まず、次のような関数 `get_player_pos()` を書くこと：

- ユーザーに新しいプレイヤー座標を `x,y,z` の形式で入力させる
- 不適切な入力を処理する
- 有効な座標のセットが入力されるまで再試行する
- プレイヤーの現在の 3D 座標を含むタプルを返す

その後、コードは以下を行う：

- 1 つ目の座標のセットを取得する
- タプルを表示し、次に各座標を個別に表示する
- 3D の原点 (0, 0, 0) までの距離を計算する（下記参照）
- 新しい座標のセットを取得する
- 2 つ目と 1 つ目の座標のセット間の距離を計算する

**距離の公式**：3D 空間の 2 点間の距離を計算するには、ユークリッド距離の公式 √((x₂ − x₁)² + (y₂ − y₁)² + (z₂ − z₁)²) を使う。

点 `(x1, y1, z1)` と `(x2, y2, z2)` の距離は `math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)` となる。これは三平方の定理を 3D に拡張したものにすぎない！

```
$> python3 ft_coordinate_system.py
=== Game Coordinate System ===

Get a first set of coordinates
Enter new coordinates as floats in format 'x,y,z': hello world
Invalid syntax
Enter new coordinates as floats in format 'x,y,z': 1.0 , 2.5, 3.0
Got a first tuple: (1.0, 2.5, 3.0)
It includes: X=1.0, Y=2.5, Z=3.0
Distance to center: 4.0311

Get a second set of coordinates
Enter new coordinates as floats in format 'x,y,z': 4,abc,5
Error on parameter 'abc': could not convert string to float: 'abc'
Enter new coordinates as floats in format 'x,y,z': 4,5,6
Distance between the 2 sets of coordinates: 4.9244
```

> 💡 スクリプトの先頭で `import math` とするだけで、`math.sqrt()` が使える。

> ℹ️ タプルは石に刻まれたデータのようなもの。一度作られたら変わることはない。

---

## Chapter VIII　Exercise 3: Achievement Hunter

| Exercise 3 | ft_achievement_tracker |
|---|---|
| ディレクトリ | `ex3/` |
| 提出ファイル | `ft_achievement_tracker.py` |
| 使用許可 | `len(), print(), import random, random.*, set(), set.union(), set.intersection(), set.difference()` |

**実績解除！** 史上最高にクールな実績システムを作る時が来た！ レア実績を解除したときの満足感はよく知っているだろう？ 今度はそのすべてを追跡するシステムを作るのだ！

このエクササイズでは、一意な実績を格納するために*セット*を使い、演算（和集合、積集合、差集合）を行ってプレイヤー間の実績コレクションを分析する必要がある。

大きな固定の実績リストを使い、プレイヤーにランダムにセットを割り当てる関数 `gen_player_achievements()` を作成すること。ランダムな個数を決め、その個数だけリストから実績を選んで*セット*を作り、返すこと。

その後、コードは以下を行う：

- 最低 4 人の異なるプレイヤーについて実績セットを生成する
- 全プレイヤーを通じて存在する（重複のない）実績をすべて把握する
- 全プレイヤーが共通して持っている実績を見つける
- 各プレイヤーについて、他の誰も持っていない実績を見つける
- 各プレイヤーについて、全実績をそろえるために足りない実績を列挙する

```
$> python3 ft_achievement_tracker.py
=== Achievement Tracker System ===

Player Alice: {'Crafting Genius', 'World Savior', 'Master Explorer', 'Collector Supreme', 'Untouchable', 'Boss Slayer'}
Player Bob: {'Crafting Genius', 'Strategist', 'World Savior', 'Master Explorer', 'Unstoppable', 'Collector Supreme', 'Untouchable'}
Player Charlie: {'Strategist', 'Speed Runner', 'Survivor', 'Master Explorer', 'Treasure Hunter', 'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind'}
Player Dylan: {'Strategist', 'Speed Runner', 'Unstoppable', 'Untouchable', 'Boss Slayer'}

All distinct achievements: {'Crafting Genius', 'Strategist', 'World Savior', 'Speed Runner', 'Survivor', 'Master Explorer', 'Treasure Hunter', 'Unstoppable', 'First Steps', 'Collector Supreme', 'Untouchable', 'Sharp Mind', 'Boss Slayer'}

Common achievements: {'Untouchable'}

Only Alice has: set()
Only Bob has: set()
Only Charlie has: {'Survivor', 'Treasure Hunter', 'First Steps', 'Sharp Mind'}
Only Dylan has: set()

Alice is missing: {'Strategist', 'Speed Runner', 'Survivor', 'Treasure Hunter', 'Unstoppable', 'Hidden Path Finder', 'First Steps', 'Sharp Mind'}
Bob is missing: {'Speed Runner', 'Survivor', 'Treasure Hunter', 'Hidden Path Finder', 'First Steps', 'Sharp Mind', 'Boss Slayer'}
Charlie is missing: {'Crafting Genius', 'World Savior', 'Hidden Path Finder', 'Unstoppable', 'Boss Slayer'}
Dylan is missing: {'Crafting Genius', 'World Savior', 'Survivor', 'Master Explorer', 'Treasure Hunter', 'Hidden Path Finder', 'First Steps', 'Collector Supreme', 'Sharp Mind'}
```

> 💡 実績の総数と、各プレイヤーに割り当てる個数を調整して、求められるすべてのセットが空でなくなる可能性が高くなるようにしよう。ところで、Python は空のセットをどう表示するだろうか？ そしてそれはなぜだろうか？

---

## Chapter IX　Exercise 4: Inventory Master

| Exercise 4 | ft_inventory_system |
|---|---|
| ディレクトリ | `ex4/` |
| 提出ファイル | `ft_inventory_system.py` |
| 使用許可 | `import sys, sys.argv, len(), print(), sum(), list(), round(), dict.keys(), dict.values(), dict.update()` |

**戦利品タイム！** RPG でインベントリを整理したことを覚えているだろうか？ あの伝説の剣を持っているか確認したことは？ 究極のインベントリシステムを作る時だ！

このエクササイズでは、インベントリのデータを格納するために*辞書*を使う必要がある。

コードはまずコマンドライン引数を解析してインベントリシステムを埋める。各引数は `<item_name>:<quantity>` の形式に従わなければならない。無効な引数（構文が不正なもの、重複した引数）はエラーメッセージとともに破棄し、有効なものを辞書に格納すること。辞書内の `<quantity>` の値は、後で計算できるよう `int` として格納すること。

インベントリを操作しよう：

- インベントリを表示する
- インベントリに含まれるすべてのアイテムのリストを作成して表示する
- インベントリ内の全アイテムの合計数量を計算して表示する
- 各アイテムについて、インベントリ全体に占める数量の割合を表示する
- 最も多いアイテムと最も少ないアイテムを報告する（同数の場合はコマンドラインで先に指定されたものを選ぶ）
- 最後に、インベントリに新しいアイテムを追加し、再度表示する

```
$> python3 ft_inventory_system.py sword:1 potion:5 shield:2 armor:3 helmet:1 sword:2 hello key:value
=== Inventory System Analysis ===
Redundant item 'sword' - discarding
Error - invalid parameter 'hello'
Quantity error for 'key': invalid literal for int() with base 10: 'value'
Got inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, 'helmet': 1}
Item list: ['sword', 'potion', 'shield', 'armor', 'helmet']
Total quantity of the 5 items: 12
Item sword represents 8.3%
Item potion represents 41.7%
Item shield represents 16.7%
Item armor represents 25.0%
Item helmet represents 8.3%
Item most abundant: potion with quantity 5
Item least abundant: sword with quantity 1
Updated inventory: {'sword': 1, 'potion': 5, 'shield': 2, 'armor': 3, 'helmet': 1, 'magic_item': 1}
```

> 💡 ゲームの開始時、インベントリはたいてい空っぽだよね ;)

---

## Chapter X　Exercise 5: Stream Wizard

| Exercise 5 | ft_data_stream |
|---|---|
| ディレクトリ | `ex5/` |
| 提出ファイル | `ft_data_stream.py` |
| 使用許可 | `next(), range(), len(), print(), import typing, typing.Generator, import random, random.*` |

**魔法の時間！** ゲームがクラッシュせずに何百万ものイベントをどう処理しているのか、不思議に思ったことはないだろうか？ Python のメモリ節約の超能力、**ジェネレータ**の世界へようこそ！

このエクササイズでは、`yield` キーワードを使った*ジェネレータ*で、データストリームをその場で生成する必要がある。すべてをメモリに格納するのではなく、必要に応じて値を生成するジェネレータ関数を実装しなければならない。

プレイヤーのリストからランダムに名前を、アクションのリストからランダムにアクションを選ぶ、終わりのないジェネレータ関数 `gen_event()` を作成すること。このジェネレータに対して `next()` が呼ばれるたびに、新しいイベントをタプル `(name, action)` として返す。

スクリプトのメイン部分から 1000 回ループし、`gen_event()` から得た 1000 個のイベントをすべて表示すること。

次に、再び `gen_event()` で生成した 10 個のタプルからなるリストを作成すること。

最後に、新しいジェネレータ関数 `consume_event` を作成すること。この関数は先ほど作成したリストを受け取り、その要素の一つをランダムに選び、リストから削除して yield する。これをリストが空になるまで繰り返す。このジェネレータは `for .. in ..` 構文の中で直接使わなければならない。

```
$> python3 ft_data_stream.py
=== Game Data Stream Processor ===
Event 0: Player bob did action run
Event 1: Player alice did action eat
Event 2: Player bob did action sleep
Event 3: Player bob did action grab
Event 4: Player dylan did action run
Event 5: Player bob did action move
Event 6: Player alice did action move
Event 7: Player dylan did action move
Event 8: Player alice did action climb
Event 9: Player bob did action sleep
Event 10: Player bob did action run
Event 11: Player bob did action swim
Event 12: Player dylan did action swim
Event 13: Player charlie did action sleep
Event 14: Player charlie did action sleep
```

[...]

```
Event 992: Player dylan did action eat
Event 993: Player alice did action sleep
Event 994: Player charlie did action move
Event 995: Player charlie did action climb
Event 996: Player bob did action release
Event 997: Player bob did action grab
Event 998: Player bob did action move
Event 999: Player alice did action move
Built list of 10 events: [('charlie', 'move'), ('dylan', 'grab'), ('alice', 'use'), ('alice', 'use'), ('charlie', 'swim'), ('bob', 'run'), ('charlie', 'move'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('charlie', 'swim')
Remains in list: [('charlie', 'move'), ('dylan', 'grab'), ('alice', 'use'), ('alice', 'use'), ('bob', 'run'), ('charlie', 'move'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('alice', 'use')
Remains in list: [('charlie', 'move'), ('dylan', 'grab'), ('alice', 'use'), ('bob', 'run'), ('charlie', 'move'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('charlie', 'move')
Remains in list: [('dylan', 'grab'), ('alice', 'use'), ('bob', 'run'), ('charlie', 'move'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('charlie', 'move')
Remains in list: [('dylan', 'grab'), ('alice', 'use'), ('bob', 'run'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('alice', 'use')
Remains in list: [('dylan', 'grab'), ('bob', 'run'), ('dylan', 'climb'), ('alice', 'use'), ('bob', 'release')]
Got event from list: ('bob', 'release')
Remains in list: [('dylan', 'grab'), ('bob', 'run'), ('dylan', 'climb'), ('alice', 'use')]
Got event from list: ('bob', 'run')
Remains in list: [('dylan', 'grab'), ('dylan', 'climb'), ('alice', 'use')]
Got event from list: ('dylan', 'climb')
Remains in list: [('dylan', 'grab'), ('alice', 'use')]
Got event from list: ('alice', 'use')
Remains in list: [('dylan', 'grab')]
Got event from list: ('dylan', 'grab')
Remains in list: []
```

---

## Chapter XI　Exercise 6: Data Alchemist

| Exercise 6 | ft_data_alchemist |
|---|---|
| ディレクトリ | `ex6/` |
| 提出ファイル | `ft_data_alchemist.py` |
| 使用許可 | `import random, random.*, print(), len(), sum(), round()` |

**ラスボス戦！** あなたはすべてのデータ構造をマスターした。次は、それらをエレガントに凝縮した形で発見する時だ！ ここであなたは真のデータ錬金術師になる！

このエクササイズでは、データを効率的に変換・フィルタリングするために、リストと辞書の*内包表記*を使う必要がある。これらはデータ処理における Python の基本的な機能である。

プレイヤー名のリストを作成すること。一部は先頭が大文字で、他はそうでないものとする。2 つのリスト内包表記を作ること。1 つ目はすべての名前を先頭大文字にした新しいリストを作り、2 つ目は元のリストのうち先頭が大文字の名前だけを含む新しいリストを作る。

次に、この全員先頭大文字にしたプレイヤー名のリストから辞書を作成しよう。名前をキーとし、値は定められた範囲でランダムに生成したスコアとする。もちろん、この辞書は内包表記で構築すること。続いて、平均より高いスコアを持つ 2 つ目の辞書を、これも内包表記で作成すること。

```
$> python3 ft_data_alchemist.py
=== Game Data Alchemist ===

Initial list of players: ['Alice', 'bob', 'Charlie', 'dylan', 'Emma', 'Gregory', 'john', 'kevin', 'Liam']
New list with all names capitalized: ['Alice', 'Bob', 'Charlie', 'Dylan', 'Emma', 'Gregory', 'John', 'Kevin', 'Liam']
New list of capitalized names only: ['Alice', 'Charlie', 'Emma', 'Gregory', 'Liam']

Score dict: {'Alice': 263, 'Bob': 666, 'Charlie': 907, 'Dylan': 170, 'Emma': 568, 'Gregory': 446, 'John': 90, 'Kevin': 527, 'Liam': 54}
Score average is 410.11
High scores: {'Bob': 666, 'Charlie': 907, 'Emma': 568, 'Gregory': 446, 'Kevin': 527}
```

> ℹ️ セットにも内包表記を使うことができる。

> **注意：** 各内包表記は 1 行で書くこと（行の長さ制限を超える場合を除く）。

---

## Chapter XII　提出と評価

いつも通り、Git リポジトリに課題を提出すること。ディフェンス（評価）で評価されるのは、リポジトリ内の作業のみである。ファイル名が正しいか、ためらわずに再確認しよう。

> ℹ️ 評価中、データ構造の選択理由の説明、コレクション操作のデモ、または分析システムへの新機能の追加を求められることがある。各データ構造の背後にある原理を理解しておくこと。

> **注意：** 提出するのは、このプロジェクトのサブジェクトで要求されたファイルのみとすること。Python のコレクション型とデータ処理テクニックの習熟を明確に示す、きれいで十分にドキュメント化されたコードを目指すこと。
