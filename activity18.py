print("Star")
import turtle
turtle.Screen().bgcolor("Levender")
screen = turtle.Screen()
screen.setup(500,900)
triangle1 = turtle.Turtle
for i in range(3):
    triangle1.forward(100)
    triangle1.right(120)
triangle1.penup()
triangle1.right(90)
triangle1.forward(65)
triangle1.pendown()
triangle1.left(90)
triangle1.forward(100)
triangle1.left(120)
triangle1.forward(100)
turtle.done()