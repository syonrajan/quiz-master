import pgzrun

WIDTH=600
HEIGHT=600


#making box
moving_box=Rect(0,0,600,100)
question_box=Rect(0,0,380,150)
timer_box=Rect(0,0,190,150)
skip_box=Rect(0,0,190,330)
answer_box1=Rect(0,0,180,155)
answer_box2=Rect(0,0,180,155)
answer_box3=Rect(0,0,180,155)
answer_box4=Rect(0,0,180,155)

#moving box
moving_box.move_ip(0,0)
question_box.move_ip(10,100)
timer_box.move_ip(400,100)
skip_box.move_ip(400,260)
answer_box1.move_ip(10,260)
answer_box2.move_ip(210,260)
answer_box3.move_ip(10,435)
answer_box4.move_ip(210,435)

answer_boxes=[answer_box1,answer_box2,answer_box3,answer_box4]

question_index=1
question_numbers=10
moving_box_message="welcome to quiz master..."+f"{question_index}/{question_numbers}"
timer_box_message=10

def draw():
    screen.fill("black")
    screen.draw.filled_rect(moving_box,"black")
    screen.draw.filled_rect(question_box,"dark blue")
    screen.draw.filled_rect(timer_box,"dark blue")
    screen.draw.filled_rect(skip_box,"dark green")

    for x in answer_boxes:
        screen.draw.filled_rect(x,"dark orange")

    screen.draw.textbox(moving_box_message,moving_box,color="white")
    screen.draw.textbox("skip",skip_box,color="white",angle=-90)
    screen.draw.textbox(str(timer_box_message),timer_box,color="white")
    


def update():
    marquee_box()


def marquee_box():
    moving_box.x=moving_box.x-2
    if moving_box.right<0:
        moving_box.left=WIDTH
















pgzrun.go()