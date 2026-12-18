import pandas as pd
import numpy as np

# Series - 1D array

# a = [1, 7, 2]
# # dataset = pd.Series(a)
# dataset = pd.Series(a, index=['x', 'y', 'z'])
# print(dataset)
# print(dataset['z'])

# a = [420, 380, 390]

# calories = {"day1": '420', "day2": 'python', "day3": [3, 5, 8]}
# my_var = pd.Series(calories, index=["day2", "day1", 'day3'])
# print(my_var)
#
# s1 = pd.Series(['200', '100', '57%', 'java', '300.12',  '400'])
# # print(s1)
# s2 = pd.to_numeric(s1, errors='coerce')
# sorted_s = s2.sort_values()
# print(s2)
# #
# sr1 = pd.Series([1, 2, 3, 4, 5])
# sr2 = pd.Series([2, 4, 6, 8, 10])

# get items of a given series not present in another given series
# print(sr1[~sr1.isin(sr2)])

# get items which are not common of two given series

# sr11 = pd.Series(np.union1d(sr1, sr2))
# print(sr11)

# sr22 = pd.Series(np.intersect1d(sr1, sr2))
# print(sr22)

# res = sr11[~sr11.isin(sr22)]
# print(res)


# 2. DataFrames - 2-dimensional structure, table

# lst = [[1, "John", 5.0], [2, "Jack", 4.1], [3, "Mary", 4.4], [4, "Mary", 4.4], [5, "Mary", 4.4]]
#
# df = pd.DataFrame(lst, columns=["#", "Name", "Score"]) #, index=["First", "Second", "Third"])
#
# # print(df.to_string(index=False))
#
# print(df["Score"].name)
# # print(df.dtypes)
# print(df["Name"].dtype)

# url = "https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(PPP)_per_capita"
# headers = {
#     "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.8127.108 Safari/537.36"
# }
# tbl = pd.read_html(url, encoding='utf-8', storage_options=headers)
# # pd.options.display.max_rows = 999
# tb2 = tbl[2]
# tb2.to_csv("wiki_gdp2.csv")
tb = pd.read_csv("wiki_gdp2.csv", header=[0,1], index_col=0)
# tb.to_csv("wiki_gdp.csv")

tb.columns = [
    col[1] if str(col[0]).startswith("CIA") else col[0]
    for col in tb.columns
]

tb.drop(columns="Year", inplace=True)
print(tb["Estimate"].astype(int))

# print(tb.head(10))
# print(tb.tail(2))
# print(tb.iloc[2:3])

print(tb.describe()) # .loc["50%"])
# print(tb.dtypes)
# print(tb.info())