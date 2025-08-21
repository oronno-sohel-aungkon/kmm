

def total_cals(bills_amt,tips_prc):
    total = bills_amt*(1+00.1*tips_prc)
    total = round(total,2)
    print(f"Please pay ${total}")

total_cals(174,60)

