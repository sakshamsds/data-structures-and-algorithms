class Cashier:

    def __init__(self, n: int, discount: int, products: list[int], prices: list[int]):
        self.store = {product: price for product, price in zip(products, prices)}
        self.n = n
        self.discount = discount
        self.customerNumber = 0

    def getBill(self, product: list[int], amount: list[int]) -> float:
        self.customerNumber += 1
        bill = 0
        for p, amt in zip(product, amount):
            bill += self.store[p] * amt
        discount = self.discount if self.customerNumber % self.n == 0 else 0
        bill = (100 - discount) * bill / 100     
        return bill


# Your Cashier object will be instantiated and called as such:
# obj = Cashier(n, discount, products, prices)
# param_1 = obj.getBill(product,amount)