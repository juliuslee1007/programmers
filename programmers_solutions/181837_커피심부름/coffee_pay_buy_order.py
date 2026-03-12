def coffee_pay(order):
    # 'cafelatte' 포함이면 5000, 그 외는 4500(americano 등)
    return sum(5000 if "latte" in coffee else 4500 for coffee in order)
