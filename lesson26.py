class circle:
    def __init__(self, radius):
        self.radius = radius
        
    def area(self):
        self.area = (self.radius * self.radius) * 3.14
        return self.area

    def perimeter(self):
        self.perimeter = 2 * 3.14 * self.radius
        return self.perimeter


obj1 = circle(int(input("Please give the radius to find the area and perimeter of the circle. ")))

print("The area is", obj1.area())
print("The perimeter / circumferece is", obj1.perimeter())