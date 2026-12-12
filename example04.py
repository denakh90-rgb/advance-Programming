EXCHANGE_RATE = 4100
amout_usd = float(input("Enter the amount in USD"))
amout_riel = amout_usd * EXCHANGE_RATE

print(f"Total amount :{amout_riel:,.2f}KHR")