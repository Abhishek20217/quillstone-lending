import csv, random
from datetime import date, timedelta

random.seed(7)
months = ["2026-05", "2026-06", "2026-07", "2026-08", "2026-09", "2026-10", "2026-11"]
month_end = {"2026-05": "2026-05-31", "2026-06": "2026-06-30", "2026-07": "2026-07-31", "2026-08": "2026-08-31",
             "2026-09": "2026-09-30", "2026-10": "2026-10-31", "2026-11": "2026-11-30"}
regions = ["London", "North West", "Midlands", "Scotland", "Wales", "South East"]
products = {"PERSONAL": 0.119, "AUTO": 0.089, "HOME_IMPROVEMENT": 0.079}

def write_csv(name, rows):
    with open(name, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

customers = []
for i in range(1, 1801):
    customers.append({"customer_id": f"CU{i:05d}", "region": random.choice(regions),
                      "employment": random.choice(["EMPLOYED", "EMPLOYED", "EMPLOYED", "SELF_EMPLOYED", "RETIRED"]),
                      "annual_income": random.randint(18, 90) * 1000})

loans, state = [], {}
for i in range(1, 2001):
    product = random.choice(list(products))
    principal = random.randint(30, 250) * 100
    term = random.choice([36, 48, 60])
    loan_id = f"LN{i:05d}"
    start = date(2024, 1, 1) + timedelta(days=random.randint(0, 800))
    loans.append({"loan_id": loan_id, "customer_id": random.choice(customers)["customer_id"], "product": product,
                  "principal": principal, "term_months": term, "interest_rate": products[product],
                  "start_date": start.isoformat()})
    state[loan_id] = {"balance": round(principal * random.uniform(0.5, 0.95), 2),
                      "instalment": round(principal / term * 1.2, 2), "missed": 0}

payments, p = [], 0
for n, m in enumerate(months):
    rows = []
    for loan in loans:
        s = state[loan["loan_id"]]
        paid = 0
        if n > 0:
            if s["missed"] == 0:
                if random.random() < 0.04:
                    s["missed"] = 1
                else:
                    paid = s["instalment"]
            else:
                r = random.random()
                if r < 0.30:
                    paid = s["instalment"] * (s["missed"] + 1)
                    s["missed"] = 0
                elif r < 0.45:
                    paid = s["instalment"]
                else:
                    s["missed"] = min(s["missed"] + 1, 4)
        if paid > 0:
            paid = round(min(paid, s["balance"]), 2)
            s["balance"] = round(s["balance"] - paid * 0.85, 2)
            p += 1
            payments.append({"payment_id": f"P{p:07d}", "loan_id": loan["loan_id"],
                             "payment_date": f"{m}-{random.randint(1, 28):02d}", "amount": paid})
        status = "CLOSED" if s["balance"] <= 0 else "ACTIVE"
        rows.append({"op": "I" if n == 0 else "U", "loan_id": loan["loan_id"],
                     "change_ts": f"{month_end[m]} 23:00:00", "outstanding_balance": max(s["balance"], 0),
                     "days_past_due": s["missed"] * 30, "loan_status": status})
    if n > 0:
        resent = [dict(x) for x in random.sample(rows, 40)]
        bad = []
        for i in range(15):
            row = dict(random.choice(rows))
            if i % 3 == 0:
                row["loan_id"] = f"LN9{i:04d}"
            elif i % 3 == 1:
                row["outstanding_balance"] = -100
            else:
                row["change_ts"] = "unknown"
            bad.append(row)
        rows = rows + resent + bad
        random.shuffle(rows)
    write_csv(f"loan_changes_{m}.csv", rows)
    print(m, len(rows))

write_csv("customers.csv", customers)
write_csv("loans.csv", loans)
write_csv("repayments.csv", payments)
print("payments", len(payments))
