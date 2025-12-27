class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __eq__(self, obj):
        if not isinstance(obj, Dog):
            return NotImplemented
        return self.name == obj.name

    def __lt__(self, value):
        return self.age < value.age

dog1 = Dog("German Shepperd", 2)
dog2 = Dog("Pitbull", 3)
dog3 = Dog("German Shepperd", 5)
print(dog1 == dog2)
print(dog1 == dog3)
print(dog1 < dog2)