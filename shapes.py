import turtle

screen = turtle.Screen()
screen.bgcolor("lightblue")
screen.title("Yin and Yang")

sas = turtle.Turtle()
sas.speed("slow")
sas.pensize(3)
sas.hideturtle()

radius = 200

sas.penup()
sas.goto(0, -radius)
sas.setheading(0)

sas.pendown()
sas.pencolor("black")
sas.fillcolor("white")
sas.begin_fill()
sas.circle(radius)
sas.end_fill()

#black part
sas.penup()
sas.goto(0, -radius)
sas.setheading(0)
sas.pendown()
sas.fillcolor("black")
sas.begin_fill()

sas.circle(radius, 180)

sas.circle(radius / 2, 180)

sas.circle(-radius / 2, 180)

sas.end_fill()

#dots
sas.penup()
sas.goto(0, radius / 2)
sas.dot(radius / 5, "white")

sas.penup()
sas.goto(0, -radius / 2)
sas.dot(radius / 5, "black")

turtle.done()