import pandas as pd
train = pd.read_csv("data/train.csv")
test = pd.read_csv("data/test.csv")
print(train.shape, test.shape)
print(train.dtypes)
print(train.describe())
print(train.isnull().sum())
print(test.isnull().sum())