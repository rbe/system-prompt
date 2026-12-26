def gross_price(net):
    return round(net * 1.19, 2)


def offer(prices):
    return [gross_price(p) for p in prices]
