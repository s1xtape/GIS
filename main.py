from transformer import get_sheet_data, transform_data
from pipeline_to_arcgis import upload_to_arcgis


def main():
    print("🔹 Отримання даних з Google Sheets...")
    rows = get_sheet_data()

    print("🔹 Трансформація...")
    headers, transformed_rows = transform_data(rows)

    print("🔹 Завантаження в ArcGIS...")
    upload_to_arcgis(headers, transformed_rows)

    print("🎉 Готово!")


if __name__ == "__main__":
    main()