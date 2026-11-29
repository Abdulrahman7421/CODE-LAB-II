from tkinter import *
import random

# Game variables
level = 1
score = 0
question_number = 0
attempt = 1
correct_answer = 0

root = Tk()
root.title("Arithmetic Quiz")
root.geometry("400x400")
root.resizable(False, False)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)

level_var = IntVar()
level_var.set(1)


def clearWindow():
    for widget in root.winfo_children():
        widget.destroy()


def displayMenu():
    clearWindow()
    Label(root, text="DIFFICULTY LEVEL", font=("Arial", 16)).grid(row=0, column=0, columnspan=2, pady=20)
    Radiobutton(root, text="1. Easy", variable=level_var, value=1).grid(row=1, column=0, columnspan=2, pady=5)
    Radiobutton(root, text="2. Moderate", variable=level_var, value=2).grid(row=2, column=0, columnspan=2, pady=5)
    Radiobutton(root, text="3. Advanced", variable=level_var, value=3).grid(row=3, column=0, columnspan=2, pady=5)
    mybuttonstart = Button(root, text="Start", width=12, command=lambda: startQuiz(level_var.get()))
    mybuttonstart.grid(row=4, column=0, columnspan=2, pady=20)


def randomInt(level):
    if level == 1:
        return random.randint(1, 9)
    elif level == 2:
        return random.randint(10, 99)
    else:
        return random.randint(1000, 9999)


def decideOperation():
    if random.randint(0, 1) == 0:
        return "+"
    else:
        return "-"


def startQuiz(chosen_level):
    global level, score, question_number
    level = chosen_level
    score = 0
    question_number = 0
    displayProblem()


def displayProblem():
    global question_number, attempt, correct_answer
    global answer_entry, message_label, submit_button

    question_number = question_number + 1
    attempt = 1

    num1 = randomInt(level)
    num2 = randomInt(level)
    operation = decideOperation()

    if operation == "+":
        correct_answer = num1 + num2
    else:
        correct_answer = num1 - num2

    clearWindow()
    Label(root, text="Question " + str(question_number) + " of 10").grid(row=0, column=0, columnspan=2)
    Label(root, text="Score: " + str(score)).grid(row=1, column=0, columnspan=2)
    Label(root, text=str(num1) + " " + operation + " " + str(num2) + " =").grid(row=2, column=0, pady=15)

    answer_entry = Entry(root, width=10)
    answer_entry.grid(row=2, column=1)

    submit_button = Button(root, text="Submit", command=checkAnswer)
    submit_button.grid(row=3, column=0, columnspan=2, pady=10)

    message_label = Label(root, text="")
    message_label.grid(row=4, column=0, columnspan=2, pady=10)


def isCorrect(user_answer):
    if user_answer == correct_answer:
        message_label.config(text="Correct!", fg="green")
        return True
    elif attempt == 1:
        message_label.config(text="Wrong! Try again.", fg="red")
        return False
    else:
        message_label.config(text="Wrong! The answer was " + str(correct_answer), fg="red")
        return False


def checkAnswer():
    global score, attempt

    try:
        user_answer = int(answer_entry.get())
    except ValueError:
        message_label.config(text="Please type a whole number.", fg="red")
        return

    if isCorrect(user_answer):
        if attempt == 1:
            score = score + 10
        else:
            score = score + 5
        submit_button.config(state="disabled")
        root.after(1000, nextQuestion)
    elif attempt == 1:
        attempt = 2
        answer_entry.delete(0, END)
    else:
        submit_button.config(state="disabled")
        root.after(1500, nextQuestion)


def nextQuestion():
    if question_number == 10:
        displayResults()
    else:
        displayProblem()


def displayResults():
    if score > 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "F"

    clearWindow()
    Label(root, text="QUIZ COMPLETE!").grid(row=0, column=0, columnspan=2, pady=10)
    Label(root, text="Score: " + str(score) + " / 100").grid(row=1, column=0, columnspan=2)
    Label(root, text="Rank: " + grade).grid(row=2, column=0, columnspan=2, pady=5)
    Label(root, text="Play again?").grid(row=3, column=0, columnspan=2, pady=10)
    mybuttonyes = Button(root, text="Yes", width=8, command=displayMenu)
    mybuttonyes.grid(row=4, column=0)
    mybuttonno = Button(root, text="No", width=8, command=root.destroy)
    mybuttonno.grid(row=4, column=1)


displayMenu()
root.mainloop()