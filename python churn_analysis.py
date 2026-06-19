import pandas as pd
import matplotlib.pyplot as plt


df = pd.read_csv("customer_churn.csv")


churn_count = df["Churn"].value_counts()

print("CHURN DISTRIBUTION")
print(churn_count)

plt.figure(figsize=(6,4))
churn_count.plot(kind="bar")

plt.title("Customer Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("churn_distribution.png", dpi=300)



gender_churn = pd.crosstab(df["gender"], df["Churn"])

print("\nGENDER VS CHURN")
print(gender_churn)

plt.figure(figsize=(6,4))
gender_churn.plot(kind="bar")

plt.title("Gender vs Churn")
plt.xlabel("Gender")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("gender_churn.png", dpi=300)



contract_churn = pd.crosstab(df["Contract"], df["Churn"])

print("\nCONTRACT VS CHURN")
print(contract_churn)

plt.figure(figsize=(8,5))
contract_churn.plot(kind="bar")

plt.title("Contract vs Churn")
plt.xlabel("Contract Type")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("contract_churn.png", dpi=300)



plt.figure(figsize=(8,5))

plt.hist(df["tenure"], bins=20)

plt.title("Customer Tenure Distribution")
plt.xlabel("Tenure (Months)")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.savefig("tenure_distribution.png", dpi=300)

print("\nAVERAGE TENURE")
print(df["tenure"].mean())



df.boxplot(column="MonthlyCharges", by="Churn", figsize=(6,5))

plt.title("Monthly Charges vs Churn")
plt.suptitle("")
plt.xlabel("Churn")
plt.ylabel("Monthly Charges")

plt.tight_layout()
plt.savefig("monthly_charges_churn.png", dpi=300)