import pandas as pd
import random
import datetime

# ✅ Define sample datai
banks = ["Chase", "Citi", "Wells Fargo", "Bank of America"]
card_types = ["Visa", "MasterCard", "AMEX", "Discover"]
account_types = ["Checking", "Savings", "Credit"]
transaction_types = ["Online Purchase", "In-Store Purchase", "ATM Withdrawal", "Bill Payment"]

# ✅ Generate 1000 fake transactions
data = []
for _ in range(1000):
    bank = random.choice(banks)
    card_type = random.choice(card_types)
    account_type = random.choice(account_types)
    card_number = "XXXX-XXXX-XXXX-" + str(random.randint(1000, 9999))  # Masked card number
    amount = round(random.uniform(5, 5000), 2)  # Random transaction amount
    transaction_type = random.choice(transaction_types)
    timestamp = datetime.datetime.now() - datetime.timedelta(days=random.randint(0, 30))  # Random past 30 days

    data.append([bank, card_type, account_type, card_number, amount, transaction_type, timestamp])

# ✅ Convert to DataFrame
df = pd.DataFrame(data, columns=["Bank", "Card_Type", "Account_Type", "Card_Number", "Transaction_Amount", "Transaction_Type", "Timestamp"])

# ✅ Save to CSV
df.to_csv("chase_transactions.csv", index=False)

print("✅ Generated 1000 transactions and saved to 'chase_transactions.csv'")
