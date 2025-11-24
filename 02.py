import turtle

depth = int(input("Enter recursion level: "))

screen = turtle.Screen()
t = turtle.Turtle()
t.speed(0)

def koch_side(n,length=200):
    if n == 0 :
        t.forward(length)
    else:
        for angle in [60,-120,60,0]:
            koch_side(n-1, length/3)
            t.left(angle) 


for _ in range(3):
    koch_side(depth)
    t.right(120)
    
screen.mainloop()
