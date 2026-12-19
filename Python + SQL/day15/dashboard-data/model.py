import os
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

base = os.path.dirname(os.path.abspath(__file__))
train_path = os.path.join(base, "data", "train_clean.csv")
test_path = os.path.join(base, "data", "test_clean.csv")
out_path = os.path.join(base, "data", "predictions.csv")

train = pd.read_csv(train_path)
test = pd.read_csv(test_path)
print("Loaded:", train.shape, test.shape)

feats = ["Gender", "Married", "Dependents", "Education", "Self_Employed",
         "ApplicantIncome", "CoapplicantIncome", "LoanAmount",
         "Loan_Amount_Term", "Credit_History", "Property_Area", "TotalIncome"]

X = pd.get_dummies(train[feats], drop_first=True).astype(float)
y = (train["Loan_Status"] == "Y").astype(int)

Xt, Xv, yt, yv = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
model = LogisticRegression(max_iter=5000).fit(Xt, yt)
print("Validation accuracy:", accuracy_score(yv, model.predict(Xv)))

Xtest = pd.get_dummies(test[feats], drop_first=True).astype(float)
Xtest = Xtest.reindex(columns=X.columns, fill_value=0)

test["Predicted_Loan_Status"] = ["Y" if p == 1 else "N" for p in model.predict(Xtest)]
test[["Loan_ID", "Predicted_Loan_Status"]].to_csv(out_path, index=False)

print("Saved:", out_path)
print(test["Predicted_Loan_Status"].value_counts())