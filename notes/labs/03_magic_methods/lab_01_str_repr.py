class Stock:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name} @ £{self.price:.2f}"

    def __repr__(self):
        return f"Stock(name={self.name!r}, price={self.price!r})"

stock1 = Stock("APPL", 23)
print(stock1)
print([stock1])