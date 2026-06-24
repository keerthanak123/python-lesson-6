import turtle
import time

# Set up the screen window
window = turtle.Screen()
window.bgcolor("black")
window.tracer(0)

# Create a visible turtle object
my_turtle = turtle.Turtle()
my_turtle.color("white")
my_turtle.shapesize(1)

def pinwheel(sides, size=20, backup=0):
  for _ in range(sides):
    my_turtle.forward(size)
    my_turtle.forward(-backup)
    my_turtle.right(360/sides)
def pinwheel(sides, size=20, backup=0):
  for _ in range(sides):
    my_turtle.forward(size)
    my_turtle.forward(-backup)
    my_turtle.right(360/sides)

def click_handler(x, y):
  my_turtle.clear()
  my_turtle.speed(0)
  # fastest speed

  my_turtle.pendown()
  pinwheel(7)
  my_turtle.penup()

def click_handler(x, y):
    my_turtle.clear()
    my_turtle.penup()
    my_turtle.goto(x, y)
    my_turtle.pendown()

    for i in range(60):
        my_turtle.forward(i * 3)
        my_turtle.right(80)
        window.update()
        
def click_handler(x,y):
   my_turtle.clear()
   my_turtle.penup()
   my_turtle.goto(x,y)
   my_turtle.pendown()

for i in range(300):
        my_turtle.forward(i * 3)
        my_turtle.right(89)
        window.update()
        time.sleep(0.001)
#second turtle
my_turtle2 = turtle.Turtle()
my_turtle2.color("light grey")
my_turtle2.shapesize(1)

def pinwheel(sides, size=20, backup=0):
  for _ in range(sides):
    my_turtle2.forward(size)
    my_turtle2.forward(-backup)
    my_turtle2.right(360/sides)
def pinwheel(sides, size=20, backup=0):
  for _ in range(sides):
    my_turtle2.forward(size)
    my_turtle2.forward(-backup)
    my_turtle2.right(360/sides)

def click_handler(x, y):
  my_turtle2.clear()
  my_turtle2.speed(0)
  # fastest speed

  my_turtle2.pendown()
  pinwheel(7)
  my_turtle2.penup()

def click_handler(x, y):
    my_turtle2.clear()
    my_turtle2.penup()
    my_turtle2.goto(x, y)
    my_turtle2.pendown()

    for i in range(300):
        my_turtle2.forward(i * 3)
        my_turtle2.right(88)
        window.update()
        
def click_handler(x,y):
   my_turtle2.clear()
   my_turtle2.penup()
   my_turtle2.goto(x,y)
   my_turtle2.pendown()

for i in range(300):
        my_turtle2.forward(i * 3)
        my_turtle2.right(89)
        window.update()
        time.sleep(0.001)
#third turtle
my_turtle3 = turtle.Turtle()
my_turtle3.color("grey")
my_turtle3.shapesize(1)

def pinwheel(sides, size=20, backup=0):
  for _ in range(sides):
    my_turtle3.forward(size)
    my_turtle3.forward(-backup)
    my_turtle3.right(360/sides)
def pinwheel(sides, size=20, backup=0):
  for _ in range(sides):
    my_turtle3.forward(size)
    my_turtle3.forward(-backup)
    my_turtle3.right(360/sides)

def click_handler(x, y):
  my_turtle3.clear()
  my_turtle3.speed(0)
  # fastest speed

  my_turtle3.pendown()
  pinwheel(7)
  my_turtle3.penup()

def click_handler(x, y):
    my_turtle3.clear()
    my_turtle3.penup()
    my_turtle3.goto(x, y)
    my_turtle3.pendown()

    for i in range(300):
        my_turtle3.forward(i * 3)
        my_turtle3.right(89)
        window.update()
        
def click_handler(x,y):
   my_turtle3.clear()
   my_turtle3.penup()
   my_turtle3.goto(x,y)
   my_turtle3.pendown()

for i in range(300):
        my_turtle3.forward(i * 3)
        my_turtle3.right(89)
        window.update()
        time.sleep(0.001)

my_turtle2 = turtle.Turtle()
my_turtle2.color("light grey")
my_turtle2.shapesize(1)

def pinwheel(sides, size=20, backup=0):
  for _ in range(sides):
    my_turtle2.forward(size)
    my_turtle2.forward(-backup)
    my_turtle2.right(360/sides)
def pinwheel(sides, size=20, backup=0):
  for _ in range(sides):
    my_turtle2.forward(size)
    my_turtle2.forward(-backup)
    my_turtle2.right(360/sides)

def click_handler(x, y):
  my_turtle2.clear()
  my_turtle2.speed(0)
  # fastest speed

  my_turtle2.pendown()
  pinwheel(7)
  my_turtle2.penup()

def click_handler(x, y):
    my_turtle2.clear()
    my_turtle2.penup()
    my_turtle2.goto(x, y)
    my_turtle2.pendown()

    for i in range(300):
        my_turtle2.forward(i * 3)
        my_turtle2.right(87)
        window.update()
        
def click_handler(x,y):
   my_turtle2.clear()
   my_turtle2.penup()
   my_turtle2.goto(x,y)
   my_turtle2.pendown()

for i in range(300):
        my_turtle2.forward(i * 3)
        my_turtle2.right(89)
        window.update()
        time.sleep(0.01)
my_turtle.onclick(click_handler)

# Keep the window open and listening for events
window.mainloop()