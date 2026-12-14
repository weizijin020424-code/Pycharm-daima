import turtle
import random
import time

# 窗口设置
wn = turtle.Screen()
wn.title("贪吃蛇")
wn.bgcolor("black")
wn.setup(width=600, height=600)
wn.tracer(0)

# 蛇头
head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("white")
head.penup()
head.goto(0,0)
head.direction = "stop"

# 食物
food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(random.randint(-280,280), random.randint(-280,280))

segments = []
score = 0

# 文字
pen = turtle.Turtle()
pen.speed(0)
pen.color("white")
pen.penup()
pen.hideturtle()
pen.goto(0, 260)
pen.write(f"分数：{score}", align="center", font=("Courier", 24, "normal"))

# 方向函数
def go_up():
    if head.direction != "down":
        head.direction = "up"
def go_down():
    if head.direction != "up":
        head.direction = "down"
def go_left():
    if head.direction != "right":
        head.direction = "left"
def go_right():
    if head.direction != "left":
        head.direction = "right"

def move():
    if head.direction == "up":
        y = head.ycor()
        head.sety(y + 20)
    if head.direction == "down":
        y = head.ycor()
        head.sety(y - 20)
    if head.direction == "left":
        x = head.xcor()
        head.setx(x - 20)
    if head.direction == "right":
        x = head.xcor()
        head.setx(x + 20)

# 键盘绑定
wn.listen()
wn.onkeypress(go_up, "w")
wn.onkeypress(go_down, "s")
wn.onkeypress(go_left, "a")
wn.onkeypress(go_right, "d")

# 主循环
while True:
    wn.update()
    # 撞墙判断
    if head.xcor()>290 or head.xcor()<-290 or head.ycor()>290 or head.ycor()<-290:
        time.sleep(1)
        head.goto(0,0)
        head.direction = "stop"
        # 清空身体
        for seg in segments:
            seg.goto(1000,1000)
        segments.clear()
        score = 0
        pen.clear()
        pen.write(f"分数：{score}", align="center", font=("Courier", 24, "normal"))

    # 吃到食物
    if head.distance(food) < 20:
        food.goto(random.randint(-280,280), random.randint(-280,280))
        # 添加身体段
        new_seg = turtle.Turtle()
        new_seg.speed(0)
        new_seg.shape("square")
        new_seg.color("gray")
        new_seg.penup()
        segments.append(new_seg)
        score +=10
        pen.clear()
        pen.write(f"分数：{score}", align="center", font=("Courier", 24, "normal"))

    # 移动身体，从后往前更新位置
    for i in range(len(segments)-1,0,-1):
        x = segments[i-1].xcor()
        y = segments[i-1].ycor()
        segments[i].goto(x,y)
    if len(segments)>0:
        x = head.xcor()
        y = head.ycor()
        segments[0].goto(x,y)

    move()
    # 撞到自己
    for seg in segments:
        if seg.distance(head) < 20:
            time.sleep(1)
            head.goto(0,0)
            head.direction = "stop"
            for s in segments:
                s.goto(1000,1000)
            segments.clear()
            score = 0
            pen.clear()
            pen.write(f"分数：{score}", align="center", font=("Courier", 24, "normal"))
    time.sleep(0.1)