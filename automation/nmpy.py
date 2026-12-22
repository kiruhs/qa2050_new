import numpy as np
from time import time
import pandas as pd

# a = np.array([1, 3, 7])
# print(type(a))
# print(a)

# num = 4_999_999
# lst = [i for i in range(num+1)]
# a = np.array(lst)
#
# st = time()
# if num in a:
#     print(f"{num} found")
# print(time() - st)
#
# st = time()
# if num in lst:
#     print(f"{num} found")
# print(time() - st)

# lst = [[[1, 2, 3], [4, 5, 6]],[[2, 5, 3], [0, 5, 6]]]
# print(lst)

# a = np.array(lst)
# print(a)
# print(a.ndim)
# print(a.shape)
# print(a.size)
# # print(lst[0])
# print(a.dtype)
# b = np.array(lst, dtype=np.int64)
# # -9223372036854775808
# # print(b)
# print(a.itemsize)
# print(b.itemsize)
# print(a.__sizeof__())
# print(b.__sizeof__())

# a = np.zeros((2,3,2))
# print(a.dtype)

# a = np.random.rand(2, 3) * 10
# print(a)
# new_a = a.view('int64')
# new_a = a.astype('int64')
# print(new_a)
# import math
# print(round(3.94497555))
# print(math.floor(3.94497555))
# print(math.ceil(5.0101538))

# z = np.random.randint(-50, 200, size=(3, 3, 3))
# print(z)

# a = np.ones((2, 3), dtype='int64')
# a = np.full((2, 3), True)
# print(a)

# lst = [[[1, 2, 3], [4, 5, 6]],[[2, 5, 3], [0, 5, 6]]]

# lst = [[1,4,0],[5,3,8], [9,4,1]]
# a = np.array(lst)
# print(a.shape)
# print(a[0][1][-1])
# a[0][1][-1] = 10
# print(a)
# a[1][1,:] = 1
# a[a > 4] = -1
# print(a)
# top_right = a[:2, 1:]
# new_a = a.copy()
# a[:2, 1:] = 7
# print(a)
# print(new_a)
# top_left = a[:2, :2]
# print(top_left)

# i = np.identity(4, dtype='int8')
# print(i)

# lst = [[1,4,0],[5,3,8],[9,4,1]]
# a = np.array(lst)
# print(a**2 + 5)

# a = np.array([[1, 2], [3, 4]])
# b = np.array([[5, 6], [-7, 8]])
#
# c = a + b
# print(c)
# print(np.abs(c))

# a = np.full((3, 2), 2)
# b = np.full((2, 3), 3)
# print(a, b, sep='\n')

# print(np.matmul(a, b))
# the same operation
# print(a @ b)

# a = np.array([[1, 2, 3],
#               [4, 5, 6]]) # shape (2, 3)
#
# b = np.array([10, 20, 30]) # shape (3, ) -> expand (1, 3) -> (2, 3)
#
# print(a + b)

# b = np.array([[5, 6], [7, 8]])
# print(b.sum(axis=1))
# print(b.sum(axis=0))
# print(b.prod(axis=1))
# print(b.min(axis=0))
# a = b
# print(a is b)
# c = b.copy()
# print(c is b)

# b = np.array([[5,6,1,4,2,3],[7,8,9,1,4,0]])
# print(b.shape)
# print(b.size)
# print(b.reshape((2, 3, 2)))

# my_data = np.array(np.arange(24).reshape((6, 4)))
# print(my_data)
# dates = pd.date_range('20261225', periods=6)
# my_df = pd.DataFrame(my_data, index=dates, columns=[1, 2, 3, 4])
# # print(my_df)
#
# # print(np.mean(my_df))
# print(my_df.loc['2026-12-27':,1:2])
# print(my_df.iloc[4:, 1:3])

# df_sal = pd.DataFrame({
#     'emp_id': [2, 3, 5],
#     'salary': [5000, 6000, 7000]
# })
#
# df_emp = pd.DataFrame({
#     'emp_id': [1, 2, 3],
#     'name': ['John', 'Mary', 'Jack']
# })
#
# result = pd.merge(df_emp, df_sal, on='emp_id')
# print(result)

# x = 0.1 + 0.2
# y = 0.3

# assert x == y
# assert np.allclose(x,y)
# print(x)
# 0.256    0011111111010000011000100100110111010010111100011010100111111100

# from decimal import Decimal
#
# assert Decimal('0.1') + Decimal('0.2') == Decimal('0.3')
# print("OK")