import turtle as t
import math
t.speed("fastest")

#create a sine wave
def sin_wave(start, finish):
    t.penup()
    t.goto(start, 0)
    t.pendown()
    for x in range(start, finish):
        t.goto(x, math.sin(math.radians(x)) * 50)
 
#create a cosine wave
def cos_wave(start, finish):
    t.penup()
    t.goto(start, math.cos(math.radians(start)) * 50)
    t.pendown()
    for x in range(start, finish):
        t.goto(x, math.cos(math.radians(x)) * 50)

#return to (0, 0)
def return_to_start():
    t.penup()
    t.goto(0, 0)
    t.pendown()
    
def main():
    sin_wave(-180, 270)
    #return_to_start()
    cos_wave(-270, 180)
    
main()