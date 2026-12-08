import turtle
import pandas

screen = turtle.Screen()
screen.title("U.S. States Game")
image = "blank_states_img.gif"
turtle.addshape(image)
turtle.shape(image)
turtle.penup()

writer = turtle.Turtle()
writer.penup()
writer.hideturtle()

game_is_on = True
score = 0

state_data = pandas.read_csv("50_states.csv")
list_of_states = state_data.state.to_list()
correct_answers = []

while game_is_on:
    line_number = 0
    answer_state = screen.textinput(title=f"Score: {score}/50", prompt="Can you name a state?").title()

    if answer_state == "Exit":
        game_is_on = False
    for answer in list_of_states:
        if answer == answer_state and answer not in correct_answers:
            correct_answers.append(answer)
            state = state_data[state_data.state == answer_state]
            y_cor = state.y[line_number]
            x_cor = state.x[line_number]
            writer.goto(x_cor, y_cor)
            writer.write(f"{answer}", align="center")
            score += 1
        if score == 50:
            game_is_on = False
        line_number += 1

states_to_learn = [state for state in list_of_states if state not in correct_answers]

learning_material = {
    "States to Learn": states_to_learn
}

learn_these = pandas.DataFrame(learning_material)
learn_these.to_csv("states_to_learn.csv")

screen.exitonclick()
