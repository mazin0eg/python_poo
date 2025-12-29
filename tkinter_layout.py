import tkinter as tk
import turtle
from solahfat import Turtle as hind
import turtle


class Layout(hind):
    def __init__(self, root, size ):
        super().__init__(size)
        self.root = root
        self.root.title("CONSTOMDRAAAAAW")
        
        self.canvas = tk.Canvas(root , width=500 , height=500)
        self.canvas.pack(side=tk.RIGHT)

        self.screen = turtle.TurtleScreen(self.canvas)
        self.turtle  = turtle.RawTurtle(self.screen)
        self.turtle.speed(2)

        self.frame = tk.Frame(root)
        self.frame.pack(side=tk.LEFT , padx=10)
        self.entry = tk.Entry(self.frame)
        self.entry.pack(fill='x')

        self.buttom = tk.Button(self.frame , text='morba3' , command=self.eatilmorba3size).pack(fill='x')
        self.buttom = tk.Button(self.frame , text='moutmat' , command=self.eatilmoutlatsize).pack(fill='x')
        self.buttom = tk.Button(self.frame , text='nejma' , command=self.eatilnejmasize).pack(fill='x')
        self.buttom = tk.Button(self.frame , text='da2ira' , command=self.eatilda2irasize).pack(fill='x')
        self.buttom = tk.Button(self.frame , text='hamoussa' , command=self.eatilhindqlieb).pack(fill='x')
        self.buttom = tk.Button(self.frame , text='clear' , command=self.clear).pack(fill='x')
        self.turtle.color("red")



    def clear(self):
        self.turtle.clear()
        self.turtle.penup()
        self.turtle.home()
        self.turtle.pendown()

    def eatilmorba3size(self):
        size = int(self.entry.get())
        self.morba3(size)

    def eatilmoutlatsize(self):
        size = int(self.entry.get())
        self.motlat(size)

    def eatilnejmasize(self):
        size = int(self.entry.get())
        self.nejma(size)


    def eatilda2irasize(self):
        size = int(self.entry.get())
        self.da2ira(size)

    def eatilhindqlieb(self):
        size = int(self.entry.get())
        self.qlieb(size)


    


        
        



