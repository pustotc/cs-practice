import csv


def load_sales_data(filepath):

    records = []
    with open(filepath, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            record = {
                "city": row["City"],
                "product_line": row["Product line"],
                "unit_price": float(row["Unit price"]),
                "quantity": int(row["Quantity"]),
                "date": row["Date"],
                "rating": float(row["Rating"]),
            }
            records.append(record)
    return records


if __name__ == "__main__":
    data = load_sales_data("data/source.csv")
    print(f"Успешно загружено строк: {len(data)}")
    print("Пример первой записи:", data[0])
