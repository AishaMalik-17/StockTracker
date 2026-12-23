STOCK_PRICES = {"AAPL": 180, "TSLA": 250, "GOOGL": 140, "MSFT": 330, "AMZN": 125}

def main():
    print("=== STOCK PORTFOLIO TRACKER ===")
    print("Available stocks:", ", ".join(f"{k} (${v})" for k, v in STOCK_PRICES.items()))
    print("Type 'done' when finished.\n")

    portfolio = {}
    while True:
        print()
        name = input("Stock name: ").strip().upper()
        if name == "DONE":
            break
        if name not in STOCK_PRICES:
            print("Stock not found. Try again.")
            continue
        try:
            qty = int(input("Quantity: "))
            if qty <= 0:
                raise ValueError
        except ValueError:
            print("Enter a positive whole number.")
            continue
        portfolio[name] = portfolio.get(name, 0) + qty

    if not portfolio:
        print("No stocks entered.")
        return

    total = 0
    lines = []
    for name, qty in portfolio.items():
        value = qty * STOCK_PRICES[name]
        total += value
        lines.append(f"{name}: {qty} x ${STOCK_PRICES[name]} = ${value}")
    lines.append(f"TOTAL INVESTMENT: ${total}")

    print("\n--- Portfolio Summary ---")
    print("\n".join(lines))

    if input("\nSave to file? (y/n): ").strip().lower() == "y":
        with open("portfolio.txt", "w") as f:
            f.write("\n".join(lines) + "\n")
        print("Saved to portfolio.txt")


main()
