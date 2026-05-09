# Calculating the area of a rectangle by user input
import math
l = float(input("What is the length of the Rectangle?"))
w = float(input("What is the width of the Rectangle?"))

area = l * w
print(f"The area of the rectangle is {round(area,2)}unit^2")
per = 2 * (l + w)
print(f"The perimeter of the rectangle is {round(per,2)}unit")

# area of a circle
r = float(input("What is the radius of your circle?"))
are = math.pi * math.pow(r, 2)
print(f"The area of the circle is {round(are, 2)}unit^2")