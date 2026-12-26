"""Creates sales.db with SYNTHETIC data (South drops in Nov 2026)."""
import random, sqlite3

def build(path="sales.db"):
    random.seed(42)
    db = sqlite3.connect(path)
    db.execute("DROP TABLE IF EXISTS sales")
    db.execute("CREATE TABLE sales(month TEXT, region TEXT, product TEXT, units INT, revenue INT)")
    prices = {"Phone": 60000, "Laptop": 90000, "Watch": 30000}
    for m in range(1, 12):
        for region in ["North", "South", "East", "West"]:
            for product, price in prices.items():
                units = random.randint(80, 120)
                if region == "South" and m == 11:
                    units //= 2
                db.execute("INSERT INTO sales VALUES(?,?,?,?,?)",
                           (f"2026-{m:02d}", region, product, units, units * price))
    db.commit(); db.close()

if __name__ == "__main__":
    build(); print("sales.db created")
