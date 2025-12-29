from arcgis.gis import GIS
from arcgis.features import FeatureLayer

FEATURE_LAYER_URL = (
    "https://services8.arcgis.com/KEfMfAbvB81PuRGi/arcgis/rest/services/"
    "test_layer_35_zip/FeatureServer/0"
)


def parse_float(value):
    """
    Перетворює '30,1234' або '30.1234' у float
    """
    if value in ("", None):
        return None
    try:
        return float(str(value).replace(",", "."))
    except ValueError:
        return None


def upload_to_arcgis(headers, rows):
    gis = GIS()  # anonymous
    layer = FeatureLayer(FEATURE_LAYER_URL, gis)

    features = []

    for row in rows:
        src = dict(zip(headers, row))

        x = parse_float(src.get("long"))
        y = parse_float(src.get("lat"))

        if x is None or y is None:
            continue

        features.append({
            "geometry": {
                "x": x,
                "y": y,
                "spatialReference": {"wkid": 4326}
            },
            "attributes": {
                "date_1": src.get("Дата"),
                "Область": src.get("Область"),
                "city": src.get("Місто"),
                "value_1": src.get("Значення 1", 0),
                "value_2": src.get("Значення 2", 0),
                "value_3": src.get("Значення 3", 0),
                "value_4": src.get("Значення 4", 0),
                "value_5": src.get("Значення 5", 0),
                "value_6": src.get("Значення 6", 0),
                "value_7": src.get("Значення 7", 0),
                "value_8": src.get("Значення 8", 0),
                "value_9": src.get("Значення 9", 0),
                "value_10": src.get("Значення 10", 0),
                "long": x,
                "lat": y
            }
        })

    print(f"📍 Підготовлено обʼєктів: {len(features)}")

    if not features:
        print("❌ Немає обʼєктів для завантаження")
        return

    result = layer.edit_features(adds=features)
    print("✅ ArcGIS response:")
    print(result)