# Data Quest（日本語訳）

**Python のコレクションをマスターする**

**概要：** データエンジニアとしてデジタルの世界を旅しよう！　ゲームのデータを作って処理しながら、Python の強力なデータ構造をマスターします。

バージョン：3.1

> 原文：42 subject「Data Quest — Mastering Python Collections」（英語）。プログラムの実行例の出力は、提出物でそのまま使う文字列なので英語のまま残しています。PDFで折り返されていた長い出力行は、1行につなげて載せています。

## 目次

- I　前書き
- II　AIの利用について
- III　はじめに
- IV　共通の指示
  - IV.1　全般的なルール
  - IV.2　追加のガイドライン
- V　Exercise 0：Command Quest（コマンドの冒険）
- VI　Exercise 1：Score Cruncher（スコア集計）
- VII　Exercise 2：Position Tracker（位置の追跡）
- VIII　Exercise 3：Achievement Hunter（実績ハンター）
- IX　Exercise 4：Inventory Master（インベントリ管理）
- X　Exercise 5：Stream Wizard（ストリームの魔法使い）
- XI　Exercise 6：Data Alchemist（データの錬金術師）
- XII　提出について

## 第I章　前書き

Twitter が急成長していた初期のころ、スケーリングとは単にサーバーを増やすことではありませんでした。大規模になった途端に重要になった、小さな判断を一つひとつ直していくことでした。何度も見られたパターンの一つが、単純な順番に並んだデータ構造（リストや配列など）を使っていたことです。それらは手軽で、アクセスが少ないうちはまったく問題ありませんでした。ところが、ユーザー数が爆発的に増えました。かつては数マイクロ秒で終わっていた「これはもう存在する？」のような処理が毎秒何百万回も実行されるようになり、気づかないうちに性能のボトルネックになっていったのです。ロジックとしては何も間違っていませんでした。コードはきれいで正しかったのに、コンテナの選択を誤ったせいで、線形時間の処理が本番環境の頭痛の種になったのです。ハッシュを使ったデータ構造に置き換えると、多くの場合、ほとんど魔法のように問題が解決しました。これは、大規模な環境ではデータ構造の選び方がそのままアルゴリズムの性能を決める、ということをよく思い出させてくれる話です。

## 第II章　AIの利用について

### ● 背景

学習の過程で、AIはさまざまな作業を手助けしてくれます。AIツールのいろいろな機能や、それが作業をどう支援できるかを時間をかけて試してみてください。ただし、常に慎重に扱い、結果を批判的に評価してください。コードであれ、ドキュメントであれ、アイデアであれ、技術的な説明であれ、自分の質問が適切だったか、生成された内容が正確かを完全に確信することはできません。仲間は、ミスや見落としを防ぐための貴重な存在です。

### ● 主なメッセージ

- 繰り返しの作業や面倒な作業を減らすためにAIを使う。
- 将来のキャリアに役立つプロンプトのスキル（コーディング・非コーディングの両方）を身につける。
- AIシステムの仕組みを学び、よくあるリスク・バイアス・倫理的問題を予測して避けられるようにする。
- 仲間と一緒に取り組むことで、技術的スキルとパワースキル（対人・思考面のスキル）の両方を伸ばし続ける。
- 自分が完全に理解し、責任を持てるAI生成コンテンツだけを使う。

### ● 学習者のルール

- AIツールを時間をかけて試し、その仕組みを理解すること。そうすることで倫理的に使い、潜在的なバイアスを減らせる。
- プロンプトを書く前に、問題についてよく考えること。そうすれば、正確な用語を使った、より明確で詳しく、的を射たプロンプトが書ける。
- AIが生成したものは何でも、体系的に確認し、見直し、疑い、テストする習慣をつけること。
- 常に仲間のレビューを求めること。自分だけの確認に頼らない。

### ● このフェーズで得られるもの

- 汎用的なプロンプトスキルと、特定分野向けのプロンプトスキルの両方を身につける。
- AIツールを効果的に使い、生産性を高める。
- 計算論的思考、問題解決力、適応力、協働する力を引き続き強化する。

### ● 補足と例

- 試験や評価など、本当に理解していることを示さなければならない場面に定期的に出会います。準備を怠らず、技術的スキルと対人スキルの両方を磨き続けてください。
- 自分の考えを説明したり仲間と議論したりすると、理解の穴が見えることがよくあります。仲間との学び合いを優先してください。
- AIツールはあなた固有の状況を知らないことが多く、一般的な回答になりがちです。同じ環境にいる仲間のほうが、より的確で正確な意見をくれます。
- AIは最もありそうな答えを生成する傾向がありますが、仲間は別の視点や大事なニュアンスを提供してくれます。品質チェックの役として仲間を頼りましょう。

**✓ 良い例：**
AIに「ソート関数はどうやってテストすればいい？」と聞く。いくつかアイデアが返ってくる。それを試し、結果を仲間と一緒に確認する。2人でやり方を改善していく。

**✗ 悪い例：**
AIに関数を丸ごと書かせ、プロジェクトにコピペする。ピア評価のとき、それが何をしているのか、なぜそうなっているのかを説明できない。信用を失い、プロジェクトも不合格になる。

**✓ 良い例：**
パーサーの設計にAIの助けを借りる。そのあと仲間と一緒にロジックを順に追っていく。バグを2つ見つけ、一緒に書き直す。より良く、よりきれいで、完全に理解したコードになる。

**✗ 悪い例：**
プロジェクトの重要な部分のコードを Copilot に生成させる。コンパイルは通るが、パイプをどう処理しているのか説明できない。評価のときに根拠を説明できず、プロジェクトは不合格になる。

## 第III章　はじめに

おかえりなさい、データエンジニア。デジタルの世界へようこそ！

Python の基礎を学んできた旅で、あなたは十分に準備ができています。デジタルガーデンを動かす基本的な文法をマスターし、現実のシステムをモデル化する堅牢なクラス階層を作り、想定外の事態を例外処理でうまく扱う方法を学びました。いよいよ、データエンジニアリングの中心であるコレクションとデータ構造に取り組む準備が整いました。これらをゲームを題材にして学んでいきます。

想像してみてください。1980年、パックマンのゲームの状態すべて（すべてのドット、ゴーストの位置、スコア）は、たった 16KB の RAM に収まっていました。プログラマーたちは効率化の達人でなければなりませんでした！　彼らは、データを整理することはメモリの節約のためだけではなく、ゲームの魅力を引き出すためでもあると気づいたのです。そして現在、Fortnite は 1,000 万人を超える同時接続プレイヤーを処理しており、プレイヤー一人ひとりが毎秒何千ものデータを生み出しています。原理は同じで、規模が大きくなっただけです！

Python のコレクション型は、それぞれ異なる用途のために設計されていて、それぞれ固有の特徴があります。

- リスト（list）：順序があり、インデックスでアクセスでき、拡張できる
- タプル（tuple）：順序があり、変更できず（イミュータブル）、ハッシュ化できる
- セット（set）：重複しない要素を集めた、順序のないコレクション
- 辞書（dict）：キーと値のペア

さらにその上に、ジェネレーターと内包表記（comprehension）があり、強力な書き方と動作を加えてくれます。

このクエストでは、ゲームの分析プラットフォームを支える部品を作っていきます。Exercise を1つクリアするごとに新しいデータ型が解放され、最後には Python のコレクションをデータエンジニアのように使いこなせるようになります！

> このプロジェクトから、Exercise で正式に紹介された時点で、その新しい Python のデータ構造と、それに関連するすべてのクラスメソッドを使えるようになります。

## 第IV章　共通の指示

### IV.1　全般的なルール

- プロジェクトは Python 3.10 以上で書くこと。
- プロジェクトは flake8 のコーディング基準に従うこと。
- すべての関数とメソッドに型ヒントを付けること。mypy を使って確認すること。
- 関数は、クラッシュしないように例外をうまく処理すること。
- このプロジェクトでは、コマンドライン引数を使う必要があります。import の仕組みを使って sys モジュールを読み込むことで、これを行います。import については、今後のプロジェクトでより詳しく扱います。
- ファイルの入出力（ファイル I/O）は禁止です。すべてのデータはメモリ上で、またはコマンドライン引数を通じて処理すること。
- コレクションの使い方のパターンを分かりやすく示すことに重点を置くこと。
- 各データ構造について、基本的な操作と応用的なテクニックの両方を示すこと。

> 次の標準型は、それに関連するすべてのメソッドとコンストラクタとともに使用が許可されています：str、int、float。

### IV.2　追加のガイドライン

- 割り当てられた Git リポジトリに作業を提出すること。
- このリポジトリ内の内容だけが評価されます。

## 第V章　Exercise 0：Command Quest（コマンドの冒険）

| 項目 | 内容 |
|---|---|
| Exercise | 0 |
| 名前 | ft_command_quest |
| ディレクトリ | ex0/ |
| 提出ファイル | ft_command_quest.py |
| 使用可能なもの | import sys, sys.argv, len(), print() |

ようこそ、データの冒険者！　壮大な冒険はすべて、自分の道具を理解することから始まります。デジタルの世界では、プログラムは外の世界から指示を受け取る必要があります。最初のミッションは、プログラムがユーザーからメッセージを受け取る方法を見つけることです！

いよいよリストを紹介するときです。自分でリストを作る前に、すでに存在するリストを操作してみましょう。それは、sys モジュールを通じて使えるコマンドライン引数です。その構造は C と同じく、文字列の配列です。リストの要素にアクセスし、操作する方法を調べてみてください。

コマンドライン引数として受け取ったデータを表示する、シンプルなスクリプトを作ってください。下の例をまねしてください。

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

> sys.argv リストにアクセスするには、スクリプトの先頭で「import sys」と書くだけです。

> 引数を表示するときに、プログラム名をもう一度表示しないようにする方法は複数あります。評価のときに、別の解き方について議論できるよう準備しておいてください。

## 第VI章　Exercise 1：Score Cruncher（スコア集計）

| 項目 | 内容 |
|---|---|
| Exercise | 1 |
| 名前 | ft_score_analytics |
| ディレクトリ | ex1/ |
| 提出ファイル | ft_score_analytics.py |
| 使用可能なもの | import sys, sys.argv, len(), sum(), max(), min(), print() |

ミッション説明：コマンドのやり取りをマスターしたので、次はデータのクリーンアップの時間です！　プログラムにコマンドを送るユーザーは人間なので、間違えることがあります。

この Exercise では、スコアを保存するためにリストを使い、不正な入力（例：ユーザーが数値でない値を渡したとき）をうまく処理するために try/except ブロックを使う必要があります。

ゲームのスコアをコマンドライン引数として受け取ります。次のことを行ってください：

- コマンドライン引数を処理する
- さまざまなエラーのケース（引数がない、数値でない値）を、適切なメッセージとともに処理する
- スコアを保存・整理するための新しいリストを作る
- ゲームのプレイヤーが喜びそうな基本的な統計を計算する（件数、合計、平均、最大、最小、範囲）
- ゲーム仲間に自慢できるくらいかっこいい出力にする（ここでも例をまねしてかまいません）
- 有効な入力と無効な入力の両方がコマンドラインで渡された場合は、無効なものを捨てて、残った有効な入力で処理を続ける。ただし、有効なものが1つも残らない場合は除く。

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

## 第VII章　Exercise 2：Position Tracker（位置の追跡）

| 項目 | 内容 |
|---|---|
| Exercise | 2 |
| 名前 | ft_coordinate_system |
| ディレクトリ | ex2/ |
| 提出ファイル | ft_coordinate_system.py |
| 使用可能なもの | import math, math.sqrt(), input(), round(), print() |

レベルアップ！　3D座標をマスターするときです！　3Dの世界で特定の場所にテレポートするゲームを遊んだことを覚えていますか？　あるいは、3D空間の2点間の距離を求める必要があったときのことを？　まさにそれを作ります！

この Exercise では、3D座標（x, y, z）を保存するためにタプルを使う必要があります。

まず、次のような関数 `get_player_pos()` を書いてください：

- ユーザーに、プレイヤーの新しい座標を x,y,z の形式で入力してもらう
- 不正な入力を処理する
- 有効な座標が入力されるまで、やり直しを求める
- プレイヤーの現在の3D座標を含むタプルを返す

次に、あなたのコードは：

- 1つ目の座標を取得する
- タプルを表示し、続いて各座標を個別に表示する
- 3D空間の中心（0, 0, 0）までの距離を計算する（下記参照）
- 新しい座標を取得する
- 2つ目と1つ目の座標の間の距離を計算する

**距離の公式：** 3D空間の2点間の距離を計算するには、ユークリッド距離の公式 √((x2 − x1)² + (y2 − y1)² + (z2 − z1)²) を使います。

点 (x1, y1, z1) と (x2, y2, z2) について、距離は `math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)` です。これは三平方の定理（ピタゴラスの定理）を3Dに拡張しただけのものです！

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

> math.sqrt() を使うには、スクリプトの先頭で「import math」と書くだけです。

> タプルは石に刻まれたデータのようなものです。一度作られたら、変わることはありません。

## 第VIII章　Exercise 3：Achievement Hunter（実績ハンター）

| 項目 | 内容 |
|---|---|
| Exercise | 3 |
| 名前 | ft_achievement_tracker |
| ディレクトリ | ex3/ |
| 提出ファイル | ft_achievement_tracker.py |
| 使用可能なもの | len(), print(), import random, random.*, set(), set.union(), set.intersection(), set.difference() |

実績解除！　最高にかっこいい実績システムを作るときです！　レアな実績を解除したときの、あの満足感を知っていますよね？　今度は、それらすべてを記録するシステムを作る側です！

この Exercise では、重複しない実績を保存するためにセットを使い、プレイヤー間の実績のコレクションを分析するための演算（和集合 union、積集合 intersection、差集合 difference）を行う必要があります。

関数 `gen_player_achievements()` を作ってください。この関数は、あらかじめ用意した大きな実績のリストを使って、プレイヤーにランダムに実績のセットを割り当てます。まず実績の数をランダムに決め、次にその数だけリストから実績を選んでセットを作り、それを返します。

次に、あなたのコードは：

- 少なくとも4人の異なるプレイヤーについて、実績のセットを生成する
- 全プレイヤーの中で、重複しない実績をすべて記録する
- 全プレイヤーが共通して持っている実績を見つける
- 各プレイヤーについて、他の誰も持っていない実績を見つける
- 各プレイヤーについて、全部そろえるために足りない実績を一覧にする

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

> 求められているセットがどれも空にならない可能性が高くなるように、実績の総数と、各プレイヤーに割り当てる数を調整してください。ところで、Python は空のセットをどう表示するでしょうか？　それはなぜでしょうか？

## 第IX章　Exercise 4：Inventory Master（インベントリ管理）

| 項目 | 内容 |
|---|---|
| Exercise | 4 |
| 名前 | ft_inventory_system |
| ディレクトリ | ex4/ |
| 提出ファイル | ft_inventory_system.py |
| 使用可能なもの | import sys, sys.argv, len(), print(), sum(), list(), round(), dict.keys(), dict.values(), dict.update() |

戦利品の時間です！　RPGで持ち物（インベントリ）を整理したことを覚えていますか？　あの伝説の剣を持っているか確認したことは？　究極のインベントリシステムを作るときです！

この Exercise では、インベントリのデータを保存するために辞書を使う必要があります。

あなたのコードは、まずコマンドライン引数を解析して、インベントリシステムにデータを入れます。各引数は `<item_name>:<quantity>` の形式に従う必要があります。不正な引数（構文が正しくない、重複している、など）はエラーメッセージを出して捨て、有効なものを辞書に入れてください。あとで計算ができるように、辞書の `<quantity>` の値は int として保存します。

インベントリを操作しましょう：

- インベントリを表示する
- インベントリに含まれるすべてのアイテムのリストを作って表示する
- インベントリ内の全アイテムの数量の合計を計算して表示する
- 各アイテムについて、インベントリ全体に対するその数量の割合（%）を表示する
- 最も多いアイテムと最も少ないアイテムを報告する（同数の場合は、コマンドラインで先に出てきたものを選ぶ）
- 最後に、新しいアイテムをインベントリに追加して、もう一度表示する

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

> ゲームの始まりでは、インベントリはたいてい空っぽですよね ;)

## 第X章　Exercise 5：Stream Wizard（ストリームの魔法使い）

| 項目 | 内容 |
|---|---|
| Exercise | 5 |
| 名前 | ft_data_stream |
| ディレクトリ | ex5/ |
| 提出ファイル | ft_data_stream.py |
| 使用可能なもの | next(), range(), len(), print(), import typing, typing.Generator, import random, random.* |

魔法の時間です！　ゲームがクラッシュせずに何百万ものイベントを処理できるのはなぜだろう、と思ったことはありませんか？　ジェネレーターの世界へようこそ。これは、メモリを節約できる Python の超能力です！

この Exercise では、yield キーワードを使ったジェネレーターで、その場でデータのストリームを作る必要があります。すべてをメモリに保存するのではなく、必要になったときに値を生成するジェネレーター関数を実装しなければなりません。

終わりのないジェネレーター関数 `gen_event()` を作ってください。この関数は、プレイヤーのリストからランダムに名前を1つ、アクションのリストからランダムにアクションを1つ選びます。このジェネレーターに対して next() が呼ばれるたびに、新しいイベントをタプル (name, action) として返します。

スクリプトのメイン部分から1000回ループし、`gen_event()` から得た1000個のイベントをすべて表示してください。

次に、もう一度 `gen_event()` を使って生成した、10個のタプルのリストを作ってください。

最後に、新しいジェネレーター関数 `consume_event` を作ってください。この関数は、先ほど作ったリストを受け取り、リストが空になるまで、要素を1つランダムに選び、それをリストから取り除き、yield します。このジェネレーターは、`for .. in ..` の構文の中で直接使う必要があります。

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
[...]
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

## 第XI章　Exercise 6：Data Alchemist（データの錬金術師）

| 項目 | 内容 |
|---|---|
| Exercise | 6 |
| 名前 | ft_data_alchemist |
| ディレクトリ | ex6/ |
| 提出ファイル | ft_data_alchemist.py |
| 使用可能なもの | import random, random.*, print(), len(), sum(), round() |

ラスボスの時間です！　あなたはすべてのデータ構造をマスターしました。次は、それらをエレガントに短く書く方法を知るときです！　ここであなたは真のデータ錬金術師になります！

この Exercise では、データを効率よく変換・絞り込むために、リスト内包表記と辞書内包表記を使う必要があります。これらはデータ処理のための Python の基本機能です。

プレイヤー名のリストを作ってください。一部は先頭が大文字（capitalized）で、それ以外はそうではないものにします。リスト内包表記を2つ作ってください：

- 1つ目は、すべての名前を先頭大文字にした新しいリストを作る
- 2つ目は、元のリストから、もともと先頭が大文字の名前だけを集めた新しいリストを作る

次に、すべて先頭大文字にしたプレイヤー名のリストから辞書を作りましょう。名前をキーにし、値は決められた範囲でランダムに生成したスコアにします。もちろん、この辞書は内包表記で作ります。続いて、平均より高いスコアだけを集めた2つ目の辞書を、これも内包表記を使って作ります。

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

> セットに対しても内包表記を使うことができます。

> 各内包表記は1行で書くこと（行の長さの制限を超える場合を除く）。

## 第XII章　提出について

いつもどおり、課題を Git リポジトリに提出してください。ディフェンス（評価）では、リポジトリ内の作業だけが評価されます。ファイル名が正しいか、ためらわずに再確認してください。

> 評価の際、データ構造を選んだ理由を説明したり、コレクションの操作を実演したり、分析システムに新しい機能を追加したりするよう求められることがあります。各データ構造の背後にある原理を理解しておいてください。

> 提出するのは、このプロジェクトの課題で求められているファイルだけです。Python のコレクション型とデータ処理の手法を使いこなせていることがはっきり分かる、きれいでドキュメントの整ったコードを心がけてください。
