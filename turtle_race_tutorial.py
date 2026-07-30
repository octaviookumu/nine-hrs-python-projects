import turtle
import random
import time

WIDTH, HEIGHT = 500, 500
COLORS = [
    "red",
    "green",
    "blue",
    "orange",
    "yellow",
    "black",
    "purple",
    "pink",
    "brown",
    "cyan",
]


def get_number_of_racers():
    racers = 0
    while True:
        racers = input("Enter the number of racers (2 - 10): ")
        if racers.isdigit():
            racers = int(racers)
        else:
            print("Input is not numeric... Try Again")
            continue  # jumps to top
        if 2 <= racers <= 10:
            return racers
        else:
            print("Number not in range 2-10. Try Again!")
            # no need to continue as this is the final statement


def race(colors):
    turtles = create_turtles(colors)

    while True:
        # keep moving the turtles until one gets to the top of the screen
        for turtle in turtles:
            distance = random.randrange(1, 20)
            turtle.forward(distance)

            x, y = turtle.pos()
            if y >= HEIGHT // 2 - 10:  # return the color of the winning turtle
                return colors[
                    turtles.index(turtle)
                ]  # the while loop stops running as soon as a turtle wins


def create_turtles(colors):
    turtles = []
    spacingx = WIDTH // (len(colors) + 1)

    # loop through every color and create a turtle for every color
    for i, color in enumerate(colors):  # gives the index and value of all elements
        racer = turtle.Turtle()
        racer.color(color)
        racer.shape("turtle")
        racer.left(90)  # point turtles upwards by 90 degrees
        racer.penup()  # so that when moving the turtle into position you don't draw a line wherever it goes
        racer.setpos(
            -WIDTH // 2 + (i + 1) * spacingx, -HEIGHT // 2 + 20
        )  # set position
        racer.pendown()
        turtles.append(racer)

    return turtles


def init_turtle():
    screen = turtle.Screen()
    screen.setup(WIDTH, HEIGHT)
    screen.title = "Turtle Racing!"


racers = get_number_of_racers()
init_turtle()
random.shuffle(COLORS)
colors = COLORS[
    :racers
]  # the first number of racers elements in the list e.g [1,2,3,4][:2] -> [1,2]

winner = race(colors)
print(f"The winner is the turtle with color {winner}!")
time.sleep(7)

