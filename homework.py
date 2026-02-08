import pandas as pd
import matplotlib.pyplot as plt

company_data = {
    "facecream": [2500, 2630, 2140, 3400, 3600, 2760, 2980, 3700, 3540, 1990, 2340, 2900],
    "facewash": [1500, 1200, 1340, 1130, 1740, 1555, 1120, 1400, 1780, 1890, 2100, 1760],
    "toothpaste": [5200, 5100, 4550, 5870, 4560, 4890, 4780, 5860, 6100, 8300, 7300, 7400],
    "bathingsoap": [9200, 9100, 9550, 8870, 8760, 8890, 8780, 8600, 6100, 8300, 7300, 7400],
    "shampoo": [1200, 2100, 3550, 1870, 1560, 1890, 1780, 2860, 2100, 2300, 2400, 1800],
    "moisturizer": [1500, 1200, 1340, 1130, 1740, 1555, 1120, 1400, 1780, 1890, 2100, 1760],
    "total_units": [21100, 21830, 22480, 22280, 20960, 22895, 21780, 24360, 25320, 26780, 26040, 25860],
    "total_profit": [211000, 218300, 224800, 222800, 209600, 228950, 217800, 243600, 253200, 267800, 260400, 258600]
}

month = [1, 2, 3 ,4, 5, 6, 7, 8, 9, 10, 11, 12]

df = pd.DataFrame(company_data, index=month)

def company_sale_line_chart():
    plt.plot(df.index, df['facecream'], marker='o', label='Face Cream', linestyle='--', color='teal', linewidth=3, markerfacecolor='black')
    plt.plot(df.index, df['facewash'], marker='o', label='Face Wash', linestyle='--', color='magenta', linewidth=3, markerfacecolor='black')
    plt.plot(df.index, df['toothpaste'], marker='o', label='Toothpaste', linestyle='--', color='yellow', linewidth=3, markerfacecolor='black')
    plt.plot(df.index, df['bathingsoap'], marker='o', label='Bathing Soap', linestyle='--', color='orange', linewidth=3, markerfacecolor='black')
    plt.plot(df.index, df['shampoo'], marker='o', label='Shampoo', linestyle='--', color='blue', linewidth=3, markerfacecolor='black')
    plt.plot(df.index, df['moisturizer'], marker='o', label='Moisturizer', linestyle='--', color='purple', linewidth=3, markerfacecolor='black')
    plt.plot(df.index, df['total_units'], marker='o', label='Total Units', linestyle='--', color='green', linewidth=3, markerfacecolor='black')
    plt.plot(df.index, df['total_profit'], marker='o', label='Total Profit', linestyle='--', color='red', linewidth=3, markerfacecolor='black')
    plt.title("Company sales graph")
    plt.xlabel("Month number")
    plt.ylabel("Sales")
    plt.legend()
    plt.show()

company_sale_line_chart()

def company_sale_bar_chart():
    plt.bar(df.index, df['facecream'], label='Face Cream', color='teal')
    plt.bar(df.index, df['facewash'], label='Face Wash', color='magenta')
    plt.title("Comparison graph")
    plt.xlabel("Month number")
    plt.ylabel("Sales")
    plt.legend()
    plt.show()

company_sale_bar_chart()