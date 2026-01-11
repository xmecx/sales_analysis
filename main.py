import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("data.csv")

print("Дані:")
print(df)

print("\nІнформація про таблицю:")
print(df.info())

df["total_price"] = df["price"] * df["quantity"]

print("\nТаблиця з total_price:")
print(df)

total_revenue = df["total_price"].sum()
print("\nЗагальний дохід:", total_revenue)

revenue_by_category = df.groupby("category")["total_price"].sum()

print("\nДохід по категоріях:")
print(revenue_by_category)

part = df.groupby("category")["total_price"].sum()
total = df["total_price"].sum()

percentage = (part / total * 100).round(2)

summary = pd.DataFrame({
    "revenue": revenue_by_category,
    "percentage": percentage
})

print("\nПідсумкова таблиця:")
print(summary)

revenue_by_product = df.groupby("product")["total_price"].sum()

top_product = revenue_by_product.idxmax()
top_revenue = revenue_by_product.max()
top_product_percentage = round(top_revenue / total * 100, 2)

print("\nТоп продукт:")
print(f"{top_product} — {top_revenue}")
print(f"Частка від загального доходу: {top_product_percentage}%")

# Графік доходу по категоріях
revenue_by_category.plot(kind="bar")

plt.title("Дохід по категоріях")
plt.xlabel("Категорія")
plt.ylabel("Дохід")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("revenue_by_category.png")
plt.close()


# Графік доходу по продуктах
revenue_by_product = df.groupby("product")["total_price"].sum()

revenue_by_product.sort_values(ascending=False).plot(kind="bar")

plt.title("Дохід по продуктах")
plt.xlabel("Продукт")
plt.ylabel("Дохід")
plt.xticks(rotation=45)

plt.tight_layout()
plt.savefig("revenue_by_product.png")
plt.close()