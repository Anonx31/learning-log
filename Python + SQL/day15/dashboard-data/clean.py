import pandas as pd
train = pd.read_csv("data/train.csv")
test = pd.read_csv("data/test.csv")

for df in (train, test):
    for c in ["Gender","Married","Dependents","Self_Employed","Credit_History"]:
        df[c] = df[c].fillna(train[c].mode()[0])
    for c in ["LoanAmount","Loan_Amount_Term"]:
        df[c] = df[c].fillna(train[c].median())
    df["TotalIncome"] = df["ApplicantIncome"] + df["CoapplicantIncome"]

train.to_csv("data/train_clean.csv", index=False)
test.to_csv("data/test_clean.csv", index=False)
print(train.isnull().sum().sum(), test.isnull().sum().sum())