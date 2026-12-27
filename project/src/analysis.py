import os
import numpy as np
from load_data import load_sales_data

def calc_revenue(row):
    '''Выручка (цена * количество)'''
    return row["unit_price"] * row["quantity"]

def calc_total_revenue(records):
    '''Общая выручка по всем записям'''
    total = 0.0
    for row in records:
        total += calc_revenue(row)
    return total

def calc_average_check(records):
    '''Средний чек'''
    if not records:
        return 0.0
    return calc_total_revenue(records) / len(records)

def get_top_category(records):
    '''Категория товаров с наибольшей выручкой'''
    by_category = {}
    for row in records:
        cat = row["product_line"]
        by_category[cat] = by_category.get(cat, 0.0) + calc_revenue(row)

    top_cat = max(by_category, key=by_category.get)
    return top_cat, by_category[top_cat], by_category

def get_revenue_by_month(records):
    '''Выручка за месяц'''
    month_names = {
        "1": "Январь", "01": "Январь",
        "2": "Февраль", "02": "Февраль",
        "3": "Март", "03": "Март",
    }
    by_month = {}
    for row in records:
        date_str = row["date"]
        if "/" in date_str:
            m_num = date_str.split("/")[0]
        else:
            m_num = date_str.split("-")[1]
        m_name = month_names.get(m_num, f"Месяц {m_num}")
        by_month[m_name] = by_month.get(m_name, 0.0) + calc_revenue(row)
    return by_month

def compare_cities(records, city1, city2):
    '''Сравнение выручки в выбранных городах'''
    rev1 = sum(calc_revenue(r) for r in records if r["city"] == city1)
    rev2 = sum(calc_revenue(r) for r in records if r["city"] == city2)
    return rev1, rev2

def run_numpy_analysis(records):
    '''Расчёты с помощью одномерного и двумерного массивов np'''
    print("\n--- Блок NumPy ---")
    values = np.array([calc_revenue(r) for r in records])
    print("Форма массива values:", values.shape)
    print(f"Среднее: {values.mean():.2f}, Максимум: {values.max():.2f}")

    above_average = values[values > values.mean()]
    print("Количество покупок выше среднего:", len(above_average))

    table = np.array([[r["unit_price"], r["quantity"]] for r in records])
    print("Форма таблицы (цена, количество):", table.shape)
    print("Первые 3 строки и 2 столбца:\n", table[:3, :2])

def main():
    records = load_sales_data("data/source.csv")
    rows_count = len(records)
    total_rev = calc_total_revenue(records)
    top_cat, top_cat_rev, _ = get_top_category(records)
    monthly_rev = get_revenue_by_month(records)
    yangon_rev, naypyitaw_rev = compare_cities(records, "Yangon", "Naypyitaw")
    avg_check = calc_average_check(records)
    lines = [
        f"Строк в файле: {rows_count}",
        f"Общая выручка (без налога): {total_rev:.2f}",
        f"Самая доходная категория: {top_cat} ({top_cat_rev:.2f})",
        f"Выручка в январе: {monthly_rev.get('Январь', 0):.2f}",
        f"Выручка в феврале: {monthly_rev.get('Февраль', 0):.2f}",
        f"Выручка в марте: {monthly_rev.get('Март', 0):.2f}",
        f"Сравнение городов: Yangon - {yangon_rev:.2f}, Naypyitaw - {naypyitaw_rev:.2f}",
        f"Средний чек (среднее price * quantity): {avg_check:.2f}",
    ]
    output_text = "\n".join(lines)
    print(output_text)
    os.makedirs("results", exist_ok=True)
    with open("results/answers.txt", mode="w", encoding="utf-8") as f:
        f.write(output_text + "\n")
    run_numpy_analysis(records)

if __name__ == "__main__":
    main()

