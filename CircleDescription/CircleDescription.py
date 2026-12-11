#CircleDescription.py

""" This program gives an introduction of the author and will give the circumference
and area for the given circle radius"""

print("My name is Ahmed Rabie.\nI am a computer science major.")

hometown = "Cairo, Egypt." 
print("I am from ", hometown)

print("\nI will find the circumference and area of circle for you.\n")

radius1 = float(input("Input your circle radius:\n")) #the user should input their radius to get circumference and area

pi = 3.1415926536 #constant number

circumference1 = 2 * pi * radius1
print("\nThe circumference is ", circumference1)

area1 = pi * radius1 ** 2
print("The area is ", area1)
