from turtle import Turtle, Screen
from prettytable import PrettyTable
pt = PrettyTable()
pt.add_column("Name", ["Alice", "Bob", "Charlie"])
pt.add_column("Age", [24, 25, 26])

pt.align = "l"
print(pt)
timmy = Turtle()
print(timmy)
timmy.shape("turtle")
timmy.forward(100)
timmy.right(90)
timmy.forward(100)
timmy.penup()


locals()
timmy.right(90)
timmy.forward(100)
timmy.right(90)
timmy.forward(100)
my_screen = Screen()
print(my_screen.canvheight)
my_screen.exitonclick()