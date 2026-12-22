USD_RATE = {"USD" : 1.00, "EUR" : 1.10, "GBP" : 1.25, "JPY" : 0.007, "CAD" : 0.75}

def buy_items(funds, items): 
    item_usd = (round(USD_RATE.get(exchange)*float(value), 6) for value, exchange in items)
    fund_usd = USD_RATE.get(funds[1])*float(funds[0])
    
    for to_buy, item in enumerate(item_usd):
        if fund_usd >= item: 
            fund_usd = round(fund_usd - item, 6)
        else: 
            return f"Buy the first {to_buy} items."
    return "Buy them all!"

print(buy_items(["200.00", "USD"], [["50.00", "USD"], ["40.00", "EUR"], ["30.00", "GBP"], ["5000", "JPY"], ["25.00", "CAD"], ["20.00", "USD"]]))
