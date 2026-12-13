import turtle

# wn = turtle.Screen()
# wn.setup(width=800, height=600)
#
# t = turtle.Turtle()

# i = 0
#
# t.begin_fill()
# while i < 4:
#     t.forward(100)
#     t.left(90)
# t.end_fill()
#
# turtle.done()

# t.shape("turtle")
# t.color("red")
#
# i = 0
# number_of_squares = 72
# while i < number_of_squares:
#     j = 0
#     while j < 4:
#         t.forward(100)
#         t.left(90)
#         j += 1
#     t.left(360 / number_of_squares)
#     i += 1

# turtle.done()

# import random
#
# # random.randint(1, 10)
# random.choice(['red', 'green', 'blue'])
# t.shape("turtle")
# t.penup()
# t.color("red")
# i = 5
# while i < 300:
#     t.stamp()
#     t.forward(i)
#     t.right(42)
#     i += 2
#
# turtle.done()
import random
import time

screen_size = 800
wn = turtle.Screen()
wn.setup(width=screen_size, height=screen_size)

turtle.delay(0)

snake = turtle.Turtle()
snake.speed(0)
snake.shape("square")
snake.penup()

turtle.onkeypress(lambda: snake.setheading(90), "Up")
turtle.onkeypress(lambda: snake.setheading(-90), "Down")
turtle.onkeypress(lambda: snake.setheading(180), "Left")
turtle.onkeypress(lambda: snake.setheading(0), "Right")
turtle.listen()

food = turtle.Turtle()
food.penup()
food.speed(0)
food.color('green')
food.shape("circle")
food.goto(random.randint(-screen_size // 4, screen_size // 4), random.randint(-screen_size // 4, screen_size // 4))

while True:
    snake.forward(5)
    snake.stamp()
    snake.clearstamps(1)

    if snake.distance(food) < 20:
        food.goto(random.randint(-screen_size // 4, screen_size // 4), random.randint(-screen_size // 4, screen_size // 4))
        snake.color(random.choice(["red", "green", "blue"]))
        snake.stamp()
        snake.stamp()

    if snake.xcor() > screen_size // 2 or snake.xcor() < -screen_size // 2:
        exit()

    if snake.ycor() > screen_size // 2 or snake.ycor() < -screen_size // 2:
        exit()

    time.sleep(0.01)