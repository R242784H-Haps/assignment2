# Base class
class Shape:
    def __init__(self, name="Shape"):
        self.name = name
        print(f"Initializing a {self.name}")

    def calculate_area(self):
        print("Base Shape calculate_area() called (does nothing)")
        return 0


# Child Class
class Rectangle(Shape):
    def __init__(self, width, height):
        # Call the base class constructor
        super().__init__(name="Rectangle")
        self.width = width
        self.height = height

    def calculate_area(self):
        # Call the base class method first (even though it does nothing)
        super().calculate_area()

        # Rectangle-specific implementation
        area = self.width * self.height
        print(f"The area of the rectangle is {area}")
        return area


# Example usage
rect = Rectangle(4, 6)
rect.calculate_area()
