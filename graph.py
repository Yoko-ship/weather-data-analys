import matplotlib.pyplot as plt


def draw_graph_by_average(df):
    plt.figure(figsize=(12,5))
    plt.plot(df["Year"],df["average_temp"])
    plt.title("Температура по годам")
    plt.xlabel("Год")
    plt.ylabel("Температура")
    plt.show()

def draw_graph_by_minimum(df):
    plt.figure(figsize=(12,5))
    plt.plot(df["Minimum_Temp_Month"],df["minimum_temp"])
    plt.title("Минимальная температура по месяцам")
    plt.xlabel("Месяц")
    plt.ylabel("Минимальная температура")
    plt.show()

def draw_graph_by_maximum(df):
    plt.figure(figsize=(12,5))
    plt.plot(df["Maximum_Temp_Month"],df["Max_Temp"])
    plt.title("Максимальная температура по месяцам")
    plt.xlabel("Месяц")
    plt.ylabel("Максимальная температура")
    plt.show()