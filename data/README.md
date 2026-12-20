# Local-Watch 地図データ

## 第1マップ：福岡県柳川市・沖端地区

初期マップの対象は沖端周辺です。道路・建物・水路をOpenStreetMapから取得してゲーム内に読み込みます。

### データの取得

1. [沖端マップ取得ツール](../tools/okinahata-import.html)を開く。
2. 「沖端の地図データを取得」を押す。
3. 取得後、表示される3つのボタンからファイルを個別にダウンロードする。
4. `roads.geojson`、`buildings.geojson`、`water.geojson` をこの `data/` フォルダにアップロードする。
5. GitHub Pagesのゲームを再読み込みする。

取得範囲は初期マップ向けの約1.1km × 1.3kmです。Overpassサーバーの混雑やアクセス制限で取得できない場合は、少し時間をおいて再試行してください。

## 読み込み仕様

- 道路：`highway` タグから道路幅を概算。橋（`bridge`）は水路より少し高く描画。
- 建物：建物の輪郭を3D押し出し。高さは `height` または `building:levels` を優先。
- 水路：`waterway` の線と `natural=water` の水面ポリゴンを描画。
- 建物の輪郭は簡易的なプレイヤー衝突判定にも使用。

現時点では、建物内部・細かな屋根形状・看板などは今後の景観追加で作り込む予定です。OSMの建物データがない場所は空き地として表示される場合があります。

## ライセンス

OpenStreetMapデータはOpen Database License (ODbL) の下で提供されています。公開するゲームでは出典として「Map data © OpenStreetMap contributors」を表示し、ライセンス条件を確認してください。

- https://www.openstreetmap.org/copyright
- https://overpass-turbo.eu/
