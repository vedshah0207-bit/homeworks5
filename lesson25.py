class dog:
    family = "dog"
    def __init__(self, breed, color):
        self.breed = breed
        self.color = color                  

obj1 = dog("Samoyed", "Pure White")
obj2 = dog("Vizsla", "Golden Rust")

print("The family of dog 1 is", obj1.family)
print("The family of dog 2 is", obj2.family)
print()

print("The breed of dog 1 is", obj1.breed, "\nThe color of dog 1 is", obj1.color)
print()
print("The breed of dog 2 is", obj2.breed, "\nThe color of dog 2 is", obj2.color)