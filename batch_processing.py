import pandas as pd
from faker import Faker
from datetime import datetime

fake = Faker()

data = []

# Generate 50 user activity records
for i in range(50):
    data.append({
        "user_id": i + 1,
        "username": fake.user_name(),
        "page": fake.random_element([
            "Home",
            "Products",
            "Cart",
            "Checkout",
            "Profile"
        ]),
        "timestamp": str(datetime.now())
    })

df = pd.DataFrame(data)

# Save batch data
df.to_csv("user_logs.csv", index=False)

print("Batch processing completed.")
print(df.head())