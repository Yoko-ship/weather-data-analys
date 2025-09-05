import numpy as np
import pandas as pd
from graph import draw_graph_by_average,draw_graph_by_maximum,draw_graph_by_minimum

df = pd.read_csv("Weather.csv")
average_temp_by_year = df.groupby("Date",as_index=False).mean()
minimum_temp_by_month = df.groupby("Month",as_index=False).min()
maximum_temp_by_month = df.groupby("Month",as_index=False).max()
year = average_temp_by_year["Date"]
average_temp = round(average_temp_by_year["Temperature"])
minimum_month = minimum_temp_by_month["Month"]
minimum_temp = round(minimum_temp_by_month["Temperature"])
maximum_month = maximum_temp_by_month["Month"]
maximum_temp = round(maximum_temp_by_month["Temperature"])
data = {"Year":year,"average_temp":average_temp,"Minimum_Temp_Month":minimum_month,"minimum_temp":minimum_temp,"Maximum_Temp_Month":maximum_month,"Max_Temp":maximum_temp}
df = pd.DataFrame(data)
df.to_excel("result.xlsx")

df = pd.read_excel("result.xlsx")
draw_graph_by_average(df)
draw_graph_by_minimum(df)
draw_graph_by_maximum(df)



