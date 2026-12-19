# Travel Journal Studio · AIで旅のしおりとイラスト旅行手帳を作る

[English](README.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko.md) · [Français](README.fr.md) · [Español](README.es.md)

**Travel Journal Studio** は、Codex などローカルスキルに対応した AI アシスタント向けのオープンソースのスキルです。行きたい場所のメモや旅程表、旅行ガイドの PDF をもとに、スマホとパソコンで読める旅のしおりをウェブサイトに仕立てます。

出発前は見開きで一日の流れを確認。旅先ではスマホでイラストマップをタップして、次の目的地やランチの候補をチェックできます。

[Codex へのインストール](#install) · [Python 3 でデモを試す](#demo) · [FAQ](#faq)

## 関西8日間のモデルコース

![京都のイラストマップと日付タブが並ぶ見開き](docs/screenshots/kansai-desktop.webp)

2030年1月3日〜10日の架空の関西旅行を使った中国語のデモです。日付を選ぶと、予定や食事の候補、歩数の目安が表示されます。スポットの詳細を開いたり、地図を切り替えたりできます。

<img src="docs/screenshots/kansai-mobile.webp" width="320" alt="大阪の一日を地図と一緒に見るスマホ画面" />

<a id="install"></a>
## Codex へのインストール

初回は Git で以下を実行し、クライアントを再起動します。すでにフォルダがある場合は、更新前にローカルの変更を確認してください。

```bash
git clone https://github.com/Naissy/travel-journal-studio-public.git ~/.codex/skills/travel-journal-studio
```

### 旅程表やメモから作る依頼例

> $travel-journal-studio 2027年4月5日〜9日、友人と2人で京都と大阪を巡ります。庭園と小さな喫茶店が好きです。添付の旅程表の予約は動かさず、時間が重なるところを教えてください。まずは1日分だけ、イラストマップとタップで開くスポットカード付きの旅のしおりをスマホ向けに作ってください。

<a id="demo"></a>
## Python 3 でデモを試す

クローンしたリポジトリのルートで実行すると、付属のデモを再構築できます。自分の旅程を作るには会話でスキルを呼び出します。

```bash
cd ~/.codex/skills/travel-journal-studio
python3 example/studio/build.py
python3 -m http.server 8000 --directory example/site
```

[http://localhost:8000](http://localhost:8000) · ローカルでプレビューを開きます。地図の読み込みと最新の為替レートの取得には通信が必要です。ミニガイドの内容はサンプルです。

## どこまでカスタマイズできる？

- **一日のペースとルート** — 旅程表だけでも、サイト制作まででも依頼できます。指定がなければ現地時間9時出発、夕食と移動を含めて20時帰着です。予約変更時は予定表、地図、カードをまとめて修正できます。
- **[ドット絵の旅仲間](references/traveler-profiles.md)** — オリジナルのキャラクター、似顔絵、人物なしから選べます。写真は任意です。希望すれば8問のアンケートで旅の好みをグラフにできます。
- **[旅先のミニガイド](references/destination-pocket.md)** — 交通、支払い、マナー、現地の表現を出典と確認日付きで依頼できます。複数の国や通貨にも対応できるよう、旅ごとに調査と動作確認を行います。

## FAQ

### 地図で道案内もできますか？

デモは Leaflet と OpenStreetMap を使用しています。点線は訪問順です。現在地の確認や乗換案内には別途ナビアプリをお使いください。

![宿と観光地の位置を示す地図](docs/screenshots/gps-map.webp)

### 日本以外の旅にも使えますか？

はい。目的地ごとに現地の情報源と通貨を指定できます。デモでは日本円と人民元の換算に日付付きの参考レートを使います。

<img src="docs/screenshots/pocket-guide.webp" width="650" alt="検索できるミニガイドと為替換算" />

### 予約やサイトの公開も自動ですか？

予約は別途必要です。アシスタントは編集用ファイルを用意し、画面を確認します。公開には利用者の承認が必要です。公開前に個人情報を取り除いてください。

## 開発資料とライセンス

[SKILL.md](SKILL.md) · [Workflow](references/workflow.md) · [Data contract](references/data-contract.md) · [Performance](references/loading-performance.md) · [Maintenance](references/maintenance.md) · [Contributing](CONTRIBUTING.md)

独自のコードと文書には [MIT](LICENSE) ライセンスが適用されます。デモのイラストと架空の人物は生成素材です。フォントや地図の利用条件は第三者の権利表記をご覧ください。 [THIRD_PARTY.md](THIRD_PARTY.md)
