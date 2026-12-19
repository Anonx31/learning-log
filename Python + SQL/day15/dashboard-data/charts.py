import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/train_clean.csv")
df["Approved"] = (df["Loan_Status"] == "Y").astype(int)

fig, ax = plt.subplots(2, 2, figsize=(11, 8))
for a, c in zip(ax.flat[:3], ["Credit_History", "Property_Area", "Education"]):
    (df.groupby(c)["Approved"].mean() * 100).plot.bar(ax=a, color="teal")
    a.set_title(f"Approval % by {c}")
    a.set_ylabel("%")
    a.tick_params(axis="x", rotation=0)
df.boxplot(column="LoanAmount", by="Loan_Status", ax=ax[1, 1])
ax[1, 1].set_title("LoanAmount by status")
plt.suptitle("")
plt.tight_layout()
plt.savefig("dashboard.png", dpi=110)
plt.show()