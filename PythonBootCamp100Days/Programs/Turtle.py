from turtle import Turtle, Screen
from prettytable import PrettyTable
table = PrettyTable()
# table.fields_names = ["Pokemon", "Type"]
# table.add_row(["Pikachu", "Electric"])
table.add_column("Level", [5, 10])
table.add_column("Pokemon", ["Pikachu", "Squirtle"])
print(table.align)
table.align="l"
print(table)
timmy = Turtle()
screen = Screen()
timmy.shape("turtle")
timmy.color("blue")
timmy.forward(100)
screen.exitonclick()