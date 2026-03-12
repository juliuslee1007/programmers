def pay_money(lamb: int, drink: int):
    free = lamb // 10
    payable_drink = max(0, drink - free)
    return lamb * 12000 + payable_drink * 2000
print(pay_money(10, 3))
