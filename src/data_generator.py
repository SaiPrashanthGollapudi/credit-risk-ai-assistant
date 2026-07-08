import pandas as pd
import random

customers = []

for customer_id in range(1001, 11001):

    monthly_income = random.randint(20000, 200000)
    existing_emi = random.randint(0, int(monthly_income * 0.6))
    bureau_score = random.randint(300, 900)
    employment_type = random.choice(["Salaried", "Self-Employed"])
    years_in_job = random.randint(0, 25)
    # loan_status = 1
    # if excisting_emi / monthly_income > 0.5:
    #     loan_status = 0

    # else:
    customer = {
        "customer_id": customer_id,
        "employment_type": employment_type,
        "years_in_job": years_in_job,
        "age": random.randint(21, 60),
        "monthly_income": monthly_income,
        "loan_amount": random.randint(50000, 3000000),
        "bureau_score": bureau_score,
        "existing_emi": existing_emi,
        "delinquencies": random.randint(0, 5),
        "foir": round((existing_emi / monthly_income) * 100, 2)
    }

    customers.append(customer)

df = pd.DataFrame(customers)
df.to_csv("data/customers.csv", index=False)
print("Dataset created successfully!")
print(df.head())
