import os
import matplotlib.pyplot as plt
from load_data import load_sales_data
from analysis import get_revenue_by_month, get_top_category

def plot_monthly_revenue(records):
    """1. Линейный график: выручка по месяцам."""
    monthly = get_revenue_by_month(records)
    months = ["Январь", "Февраль", "Март"]
    values = [monthly.get(m, 0) for m in months]

    fig, ax = plt.subplots()
    ax.plot(months, values, marker="o", linewidth=2, color="royalblue")
    ax.set_title("Динамика выручки по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Выручка")
    ax.grid(True, linestyle="--", alpha=0.5)
    fig.savefig("charts/by_month.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def plot_category_revenue(records):
    """2. Столбчатая диаграмма: выручка по категориям товаров."""
    _, _, by_cat = get_top_category(records)
    categories = list(by_cat.keys())
    values = list(by_cat.values())

    fig, ax = plt.subplots(figsize=(9, 5))
    ax.bar(categories, values, color="teal")
    ax.set_ylim(bottom=0)
    ax.set_title("Выручка по категориям товаров")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка")
    plt.xticks(rotation=25, ha="right")
    fig.savefig("charts/by_category.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

def main():
    os.makedirs("charts", exist_ok=True)
    records = load_sales_data("data/source.csv")
    plot_monthly_revenue(records)
    plot_category_revenue(records)
    print("Первые 2 графика сохранены в папку charts/")

if __name__ == "__main__":
    main()
