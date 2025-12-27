class Greeter:
    def __init__(self, name):
        self.name = name

    def __call__(self, greeting):
        return f"{greeting}, {self.name}"

    def __getattr__(self, attribute):
        return f"{attribute} doesn't exist"

g = Greeter("Hamza")
print(g("Morning"))
print(g.missing)