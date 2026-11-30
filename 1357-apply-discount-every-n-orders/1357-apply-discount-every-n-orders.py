
class Cashier:
    def __init__(self, n, discount, products, prices):
        self.n = n
        self.discount = discount
        self.price = dict(zip(products, prices))
        self.count = 0
    def getBill(self, product, amount):
        bill = sum(self.price[p] * a for p, a in zip(product, amount))
        self.count += 1
        if self.count % self.n == 0:
            return bill * (100 - self.discount) / 100
        return bill
