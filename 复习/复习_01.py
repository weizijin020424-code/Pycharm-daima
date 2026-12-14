class Animal:
    def __init__(self,name):
        self.name=name

    def speak(self):
        return f"{self.name} makes a sound"

class Dog(Animal):
    def speak(self):
        return f"{self.name} 汪汪"

dog=Dog("旺财")
print(dog.speak())



def fib(n):
    a,b=0,1
    for _ in range(n):
        yield a
        a,b=b,a+b

print(list(fib(5)))