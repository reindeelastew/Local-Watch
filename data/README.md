# Local-Watch 地図データ

このフォルダには、実在する道路・建物をゲーム内へ取り込むGeoJSONを置きます。

## 必要なファイル

- `roads.geojson` — 道路のLineString / MultiLineString
- `buildings.geojson` — 建物のPolygon / MultiPolygon

ファイルがまだ存在しない場合、ゲームは従来の仮想マップを表示します。

## 作成手順

1. [Overpass Turbo](https://overpass-turbo.eu/)を開き、地図上で小さな範囲（最初は一辺300〜500m程度）を選択します。
2. 次のクエリを実行します。

```overpass
[out:json][timeout:25];
(
  way["highway"]({{bbox}});
  way["building"]({{bbox}});
  relation["building"]({{bbox}});
);
out geom;
```

3. ExportからGeoJSONを書き出します。
4. [Local-Watch GeoJSON取り込みツール](../tools/osm-import.html)を開き、書き出したファイルを選択して「道路・建物データを分割」を押します。
5. ダウンロードされた `roads.geojson` と `buildings.geojson` を、この `data/` フォルダにアップロードします。
6. GitHub Pagesを再読み込みします。

## 現在の変換仕様

- 緯度・経度をゲーム内のメートル単位のローカル座標へ変換します。
- 道路の種類（`highway`）から幅を概算します。
- 建物の輪郭を押し出して3D建物にします。
- `height` または `building:levels` があれば高さに反映します。
- 建物の輪郭を使ってプレイヤーの簡易衝突判定を行います。
- ミニマップは読み込んだ道路形状に合わせます。

現段階では建物の屋根・窓・玄関・植栽などの細部は仮想マップ側ほど作り込まれていません。次の開発段階で、建物用途や道路幅に応じた日本風の景観を追加します。

## データの範囲とライセンス

最初は小さな範囲で試してください。広すぎる範囲はデータ量が増え、ブラウザの描画負荷も大きくなります。

OpenStreetMapのデータはOpen Database License (ODbL)の下で提供されています。公開するゲームでは、出典として「Map data © OpenStreetMap contributors」を表示し、ライセンス条件を確認してください。

- [OpenStreetMap著作権・ライセンス](https://www.openstreetmap.org/copyright)
- [Overpass Turbo GeoJSON形式](https://wiki.openstreetmap.org/wiki/Overpass_turbo/GeoJSON)
