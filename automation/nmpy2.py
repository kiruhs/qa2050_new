import numpy as np
import pandas as pd
from timeit import timeit
# a = np.array([0.1, 0.2, 0.343454253535, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9])
# print(a.dtype)
# b = a.astype('float32')
# print(b)
# print(b.dtype)

# a = np.full((3, 2), -1)
# print(a)
# b = np.matrix('1 2 3 4')
# print(b)
# b = np.matrix('1, 2, 3, 4')
# print(b)
# b = np.matrix('1 2; 3 4')
# print(b)

# a = np.diag([[1,2,3],[4,5,6],[7,8,9]])
# b = np.diagflat([[1,2,3],[4,5,6],[7,8,9]])
# print(b)

# c = np.tri(4,3)
# print(c)

# d = np.array([[1,2,3],[4,5,6],[7,8,9]])
# print(np.tril(d))
# print(np.triu(d))

# a = np.arange(2, 5)
# a = np.arange(1, 5, 0.5)
# a = np.arange(0, np.pi, 0.1)
# a = np.cos(np.arange(0, np.pi, 0.1))
# a = np.linspace(0, np.pi, 5)
# print(a)

# a = np.fromiter("hello", dtype='U1')
# print(a)

# DataFrame addition performance

# df = pd.DataFrame({'A': [1.4, 2, 3, -2], 'B': [4, 5.232, 6, 0]})
# 1: using iterrows - for method
# for index, row in df.iterrows():
#     df.at[index, 'A+B'] = row['A'] + row['B']

# df['A+B'] = df['A+B'].astype(float)
# print(df)

# 2: using apply
# df['A-B'] = df.apply(lambda row: row['A'] - row['B'], axis=1)
# print(df)

# 3: Vectorize

# df['A*B'] = df['A'] * df['B']
# print(df)

df = pd.DataFrame({'A': np.random.randint(1, 100, 100_000),
                   'B': np.random.randint(1, 100, 100_000)})

def iterrows_add():
    for index, row in df.iterrows():
        df.at[index, 'A+B'] = row['A'] + row['B']

def apply_add():
    df['A+B'] = df.apply(lambda row: row['A'] + row['B'], axis=1)

def vectorize_add():
    df['A+B'] = df['A'] + df['B']

vect_time = timeit(vectorize_add, number=3)
iterrows_time = timeit(iterrows_add, number=3)
apply_time = timeit(apply_add, number=3)

print(f"Vectorize time: {vect_time}")
print(f"Iterrows time: {iterrows_time}")
print(f"Apply time: {apply_time}")