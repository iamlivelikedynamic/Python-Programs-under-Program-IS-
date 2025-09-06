import turtle

# Create a graphics window
wn = turtle.Screen()
wn.setup(540, 508)  # Set window dimensions

# Create a turtle named alex
alex = turtle.Turtle()
alex.shape("turtle")
alex.color("blue")

# Take user input for destination
destination = input("Enter the destination (north/south/east/west): ").lower()

# Move the turtle based on destination
if destination == "north":
    alex.setheading(90)    # 90 degrees is up
    alex.forward(100)
elif destination == "south":
    alex.setheading(270)   # 270 degrees is down
    alex.forward(100)
elif destination == "east":
    alex.setheading(0)     # 0 degrees is right
    alex.forward(100)
elif destination == "west":
    alex.setheading(180)   # 180 degrees is left
    alex.forward(100)
else:
    alex.write("Invalid destination", font=("Arial", 14, "normal"))

# Keep the window open until closed by user
wn.mainloop()
