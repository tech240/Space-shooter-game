#import random,turtle,math,time
import random
import turtle
import math
import time

#create variable with value of score and life
score = 0
life = 3

#setup screen
screen = turtle.Screen()
screen.setup(600,600)
screen.title("Space Shooter")
screen.bgcolor("black")
screen.tracer(0)

#create shooter
shooter = turtle.Turtle()
shooter.color("green")
shooter.shape("triangle")
shooter.setheading(90)
shooter.penup()
shooter.goto(0,-250)
shooter_speed = 20

#create bullet
bullet = turtle.Turtle()
bullet.color("yellow")
bullet.shape("circle")
bullet.penup()
bullet.shapesize(0.5)
bullet.hideturtle()
bullet_speed = 20
bullet_state = "ready"

#create enemy
enemies = []
enemy_speed = 2

def create_enemy():
    enemies.clear()
    for i in range(6):
        enemy = turtle.Turtle()
        enemy.color("red")
        enemy.shape("triangle")
        enemy.setheading(-90)
        enemy.penup()
        enemy.goto(-250+i*100,200)
        enemies.append(enemy)

create_enemy()

#create score pen
pen = turtle.Turtle()
pen.color("white")
pen.penup()
pen.goto(-280,260)
pen.write(f"score : {score}   life : {life}" , font=("Arial", 12, "normal"))

#create score function
def update_score():
    pen.clear()
    pen.write(f"Score : {score}  Life : {life}" , font=("Arial", 12, "normal"))

#create shooter function
def left():
    x=shooter.xcor() - shooter_speed
    if x > -280:
        shooter.setx(x)

def right():
    x=shooter.xcor() + shooter_speed
    if x < 280:
        shooter.setx(x)


#create bullet functon (goto(shooter position))
def fire_bullet():
    global bullet_state
    if bullet_state == "ready":
        bullet_state = "fire"
        bullet.goto(shooter.xcor(),shooter.ycor() + 10)
        bullet.showturtle()
        


#collison
def is_collison(t1,t2):
    distance = math.sqrt(
        (t1.xcor()-t2.xcor())**2 + 
        (t1.ycor()-t2.ycor())**2
    )
    return distance < 20

#keyboard controlling
screen.listen()
screen.onkeypress(left,"Left")
screen.onkeypress(right,"Right")
screen.onkeypress(fire_bullet,"space")



#create enemy function (loop to while true border colison 3 enemy)
life_hit = False
while True:
    screen.update()
    time.sleep(0.02)
    life_hit = False

    
    #FIRE BULLET
    if bullet_state == "fire":
        bullet.sety(bullet.ycor() + bullet_speed)

        #bullet and border collison
        if bullet.ycor() > 300:
            bullet.hideturtle()
            bullet_state = "ready"

    #enemy movement and collison
    for ene in enemies:
        ene.sety(ene.ycor() - enemy_speed)

        #enemy and border collison
        if ene.ycor() < -260:
            ene.goto(random.randint(-280,280),260)
            life -= 1
            update_score()
            life_hit = True


        #bullet and enemy collison
        if bullet_state == "fire" and is_collison(bullet,ene):
            bullet.hideturtle()
            bullet_state = "ready"
            bullet.goto(0,-400)
            ene.goto(random.randint(-280,280),260)
            score += 10
            update_score()

        
            

    #game over
    if life <= 0:
        pen.goto(0,0)
        pen.write("GAME OVER",font=("arial" , 24 , "bold"),align= "center")
        break

    

#screen mainloop
screen.mainloop()