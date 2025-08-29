# OOP Assignment
# answers.py

# -----------------------------
# Activity 1: Design Your Own Class
# -----------------------------

# Parent class
class Superhero:
    def __init__(self, name, power, city):
        self.name = name
        self.power = power
        self.city = city

    def introduce(self):
        return f"I am {self.name}, protector of {self.city}!"

    def use_power(self):
        return f"{self.name} uses {self.power}!"


# Child class (Inheritance)
class FlyingHero(Superhero):
    def __init__(self, name, power, city, flight_speed):
        super().__init__(name, power, city)  # Inherit attributes from Superhero
        self.flight_speed = flight_speed

    def fly(self):
        return f"{self.name} flies at {self.flight_speed} km/h!"


# -----------------------------
# Activity 2: Polymorphism Challenge
# -----------------------------

class Animal:
    def move(self):
        print("The animal moves...")

class Dog(Animal):
    def move(self):
        print("🐕 The dog runs on the ground...")

class Bird(Animal):
    def move(self):
        print("🐦 The bird flies in the sky...")

class Fish(Animal):
    def move(self):
        print("🐟 The fish swims in water...")


# -----------------------------
# Main Program Execution
# -----------------------------
if __name__ == "__main__":
    print("=== Activity 1: Superhero Class ===")
    hero1 = Superhero("Batman", "Martial Arts", "Gotham")
    hero2 = FlyingHero("Superman", "Super Strength", "Metropolis", 1200)

    print(hero1.introduce())
    print(hero1.use_power())

    print(hero2.introduce())
    print(hero2.use_power())
    print(hero2.fly())

    print("\n=== Activity 2: Polymorphism Challenge ===")
    animals = [Dog(), Bird(), Fish()]
    for animal in animals:
        animal.move()
