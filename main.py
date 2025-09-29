from turtle import Screen, Turtle
import random
colors = ["red","orange","yellow","green","blue","purple"]
coordinate_y = [-100,-60,-20,20,60,100]
names = ["bob","bobby","boba","bob.jr","beebo","bop"]

is_race_on = False

screen = Screen()

screen.setup(500,400)
user_bet = screen.textinput(title="Make your bet", prompt="Which turtle will win the race? enter a color in the rainbow: ")


for turtle_index in range (0,6):
    names[turtle_index] = Turtle(shape="turtle")
    names[turtle_index].penup()
    names[turtle_index].color(colors[turtle_index])
    names[turtle_index].goto(-230,coordinate_y[turtle_index])

if user_bet:
    is_race_on = True

while is_race_on:
    for turtle in names:
        if turtle.xcor() >= 230:
            is_race_on = False
            win = turtle.pencolor()
            if win == user_bet:
                print(f"Congrats, You won! The {turtle.pencolor()} turtle got to the finish first.")
            else:
                print(f"Oh no, you lost! The {turtle.pencolor()} turtle got to the finish first.")

        rand_distance = random.randint(0, 11)
        turtle.forward(rand_distance)


screen.exitonclick()
