import pandas as pd
import numpy as np
from tabulate import tabulate
import matplotlib
import matplotlib.pyplot as plt
from time import sleep

# df = pd.read_csv("globes.csv", encoding='utf-8')
# # print(df.to_string(index=False))
# df["נפח מסחר ב- ₪"] = df["נפח מסחר ב- ₪"].str.replace(',', '').astype(float)
# df["שער עסקה"] = df["שער עסקה"].str.replace(',', '').astype(float)
# df1 = df [df["נפח מסחר ב- ₪"] < 2000]
# # print(tabulate(df1, headers='keys', tablefmt='psql', showindex=False))
# # print(df1.dropna().groupby("שער עסקה")["נפח מסחר ב- ₪"].sum())
# # print(df1.dropna().groupby("שער עסקה")["נפח מסחר ב- ₪"].mean())
#
# df1["נפח מסחר ב- ₪"].plot()
# df["שער עסקה"].plot()
#
# plt.savefig("graph.png")
# plt.show()
# plt.close()

