import turtle as t
import math
t.speed("fastest")

#draw grid to make polar curves more clear
def grid():
    t.penup()
    t.goto(0,0)
    t.pendown()
    t.goto(400,0)
    t.write("  0 or 2 pi")
    t.goto(-400,0)
    t.write("  pi")
    t.goto(0,0)
    t.goto(0,300)
    t.write("  1/2 pi")
    t.goto(0,-300)
    t.write("  3/4 pi")
    t.goto(0,0)
    
#show points along x axis    
def mark():
    for i in range(8):
        t.goto(50 * i, 0)
        t.write(i)
    t.goto(0,0)
def calc_r_cardiod(Angle):
    #HELLO, FEEL FREE TO CHANGE THE NUMERIC VALUES HERE!!!!!
    return(2 + 2 * math.cos(Angle))
    
def draw_cardiod():    
    for i in range(361):
        a = math.radians(i)
        r = calc_r_cardiod(a)
        t.goto(50 * (r * math.cos(a)), 50 * (r * math.sin(a)))
        if(i >= 360):
            break
    t.penup()
    t.goto(0,0)
    t.pendown()
    
    
def calc_r_lemniscate(Angle):
    #HELLO, FEEL FREE TO CHANGE THE NUMERIC VALUES HERE!!!!!
    return(6 * math.cos(2 * Angle))


def draw_lemniscate():
    for i in range(361):
        a = math.radians(i)
        rs = calc_r_lemniscate(a)
        if(rs < 0):
            t.goto(0,0)
        else:
            r = math.sqrt(rs)
            t.goto(50 * (rs * math.cos(a)), 50 * (rs * math.sin(a)))
        if(i >= 361):
                break
    t.penup()
    t.goto(0,0)
    t.pendown()
    
def calc_r_spiral(Angle):
    #HELLO, FEEL FREE TO CHANGE THE NUMERIC VALUES HERE!!!!!
    return(2 * math.exp(Angle / 7))


def draw_spiral():
    for i in range(361):
        a = math.radians(i)
        r = calc_r_spiral(a)
        if(r < 0):
            t.goto(0,0)
        else:
            t.goto(50 * (r * math.cos(a)), 50 * (r * math.sin(a)))
        if(i >= 361):
                break
    t.penup()
    t.goto(0,0)
    t.pendown()

def calc_r_rose(Angle):
    #HELLO, FEEL FREE TO CHANGE THE NUMERIC VALUES HERE!!!!!
    return(4 * math.sin(3 * Angle))


def draw_rose():
    for i in range(361):
        a = math.radians(i)
        r = calc_r_rose(a)
        if(r < 0):
            t.goto(0,0)
        else:
            t.goto(50 * (r * math.cos(a)), 50 * (r * math.sin(a)))
        if(i >= 361):
                break
    t.penup()
    t.goto(0,0)
    t.pendown()
    

def main():
    grid()
    mark()
    #HELLO THIS IS THE STUFF YOU CAN STOP FROM SHOWING BY PUTTING A # SYMBOL BEFORE IT!!!
    draw_cardiod()
    draw_lemniscate()
    draw_spiral()
    draw_rose()
main()