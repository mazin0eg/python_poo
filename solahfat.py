from draw import Forms
import turtle

class Turtle(Forms):
    def __init__(self ,size):
        self.size = size
        


   

    def morba3(self , size):
        self.clear()
        self.turtle.begin_fill()
        for _ in range(4):
            self.turtle.forward(size)
            self.turtle.left(90)
        self.turtle.end_fill()
        self.turtle.hideturtle()

    def motlat(self , size):
        self.clear()
        self.turtle.begin_fill()
        for _ in range(3):
            self.turtle.forward(size)
            self.turtle.left(120)
        self.turtle.end_fill()
        self.turtle.hideturtle()

    def nejma(self , size):
        self.clear()
        self.turtle.begin_fill()
        for _ in range(5):
            self.turtle.forward(size)
            self.turtle.right(144)
        self.turtle.end_fill()
        self.turtle.hide_turtle()

    def da2ira(self , size):

        self.clear()
        self.turtle.begin_fill()
        self.turtle.circle(size)
        self.turtle.end_fill()
        self.turtle.hideturtle()
    
    def qlieb(self , size):
        self.clear()
        self.turtle.begin_fill()
        self.turtle.left(140)
        self.turtle.forward(size)

        self.turtle.circle(-size / 2, 200)
        self.turtle.left(120)
        self.turtle.circle(-size / 2, 200)

        self.turtle.forward(size)
        self.turtle.end_fill()
        self.turtle.hideturtle()


        

        

        

    