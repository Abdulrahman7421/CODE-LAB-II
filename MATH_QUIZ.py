from tkinter import *
from tkinter import messagebox
import random

TOTAL_QUESTIONS = 10
FIRST_TRY_POINTS = 10
SECOND_TRY_POINTS = 5
MAX_SCORE = TOTAL_QUESTIONS * FIRST_TRY_POINTS      
DELAY_CORRECT = 1800        
DELAY_WRONG = 2500          

LEVELS = {
    1: ("Easy", 1, 9, "single digit"),
    2: ("Moderate", 10, 99, "double digit"),
    3: ("Advanced", 1000, 9999, "4-digit"),
}

COMMENTS = {
    "A+": "Outstanding work!",
    "A": "Excellent!",
    "B": "Great job!",
    "C": "Good effort!",
    "D": "Keep practising!",
    "F": "Don't give up - try again!",
}

game = {
    "level": 1,             
    "score": 0,             
    "question": 0,          
    "attempt": 1,           
    "correct_answer": 0,    
    "first_try": 0,         
    "second_try": 0,        
}

root = Tk()
root.title("Arithmetic Quiz")
root.geometry("450x560")
root.resizable(False, False)

level_var = IntVar()        
level_var.set(1)


def loadImage(filename):
    """Load a picture for the feedback. Returns None if the file is missing."""
    try:
        return PhotoImage(file=filename)
    except TclError:
        
        return None
    
correct_image = loadImage("correct.png")
wrong_image = loadImage("wrong.png")
background_image = loadImage("background.png")

app_icon = loadImage("icon.png")   # We use the icon for the windows
if app_icon is not None:
    root.iconphoto(True, app_icon)

background_label = Label(root, bg="black")
if background_image is not None:
    background_label.config(image=background_image)
background_label.place(x=0, y=0, relwidth=1, relheight=1)

def clearWindow():
    for widget in root.winfo_children():
        if widget is not background_label:
            widget.destroy()
    background_label.lower()

def addTitle(text, background="yellow", text_color="blue", outline=None):  # We add our outline colour for the title.
    """Put a coloured title at the top of the screen (with an optional coloured outline)."""
    title = Label(root, text=text, bg=background, fg=text_color,
                  font=("Arial", 20), width=22)
    if outline is not None:
        title.config(highlightbackground=outline, highlightthickness=4)
    title.pack(pady=15)

def addBottomButtons(show_menu):   # We add the back to menu option and the quit option for the user.
    """Add the 'Back to Menu' (optional) and 'Quit' buttons at the bottom."""
    frame = Frame(root)
    frame.pack(side=BOTTOM, pady=12)
    if show_menu:
        Button(frame, text="Back to Menu", width=13, command=confirmMenu).pack(side=LEFT, padx=5)
    Button(frame, text="Quit", width=13, command=confirmQuit).pack(side=LEFT, padx=5)

def confirmQuit():
    """Ask the user to confirm, then close the program."""
    if messagebox.askyesno("Quit", "Are you sure you want to quit?"):
        root.destroy()

def confirmMenu():
    """Ask the user to confirm, then go back to the difficulty menu."""
    if messagebox.askyesno("Back to menu", "Leave this quiz and go back to the menu?"):
        displayMenu()

def showImage(image): # We add the image.
    """Show a picture in the picture label under the message."""
    if image is not None:
        game["picture_label"].config(image=image)

def hideImage():
    """Clear the picture label."""
    game["picture_label"].config(image="")

def displayMenu():  # To show the user the different levels to chosse from.
    """Show the difficulty level menu at the start of the quiz."""
    clearWindow()
    addTitle("DIFFICULTY LEVEL", "black", "white", "yellow")
    addBottomButtons(False)

    Label(root, text="Choose how many digits the numbers have:",
          font=("Arial", 12)).pack(pady=5)

    level_box = Frame(root, highlightbackground="black", highlightthickness=2,
                      padx=20, pady=10)
    level_box.pack(pady=10)

    for level in LEVELS:
        name = LEVELS[level][0]
        description = LEVELS[level][3]
        Radiobutton(level_box, text=str(level) + ". " + name + " (" + description + ")",
                    variable=level_var, value=level,
                    font=("Arial", 14)).pack(anchor="w", pady=4)

    Button(root, text="Start Quiz", width=14, font=("Arial", 14),
           command=startQuiz).pack(pady=20)

def randomInt(level):
    """Return a random whole number whose size depends on the difficulty level."""
    smallest = LEVELS[level][1]
    largest = LEVELS[level][2]
    return random.randint(smallest, largest)

def decideOperation():
    """Randomly decide between addition and subtraction. Returns '+' or '-'."""
    return random.choice(["+", "-"])

def displayProblem(num1, operation, num2, question_number, score):
    """Show a question on screen and set up the box where the user types the answer."""
    clearWindow()
    addTitle(LEVELS[game["level"]][0] + " Quiz", "yellow", "blue", "black")
    addBottomButtons(True)

    Label(root, text="Question " + str(question_number) + " of " + str(TOTAL_QUESTIONS),
          font=("Arial", 12)).pack()
    score_label = Label(root, text="Score: " + str(score), font=("Arial", 12))
    score_label.pack(pady=5)

    Label(root, text=str(num1) + " " + operation + " " + str(num2) + " =",
          font=("Arial", 30, "bold"), fg="blue").pack(pady=10)

    entry = Entry(root, font=("Arial", 20), width=8, justify="center")
    entry.pack(pady=5)
    entry.focus()                                       
    entry.bind("<Return>", lambda event: checkAnswer())  

    submit_button = Button(root, text="Submit", width=12, font=("Arial", 12),
                           command=checkAnswer)
    submit_button.pack(pady=8)

    message_label = Label(root, text="", font=("Arial", 12))
    message_label.pack(pady=5)

    picture_label = Label(root)         
    picture_label.pack(pady=5)

    game["picture_label"] = picture_label
    game["entry"] = entry
    game["submit_button"] = submit_button
    game["message_label"] = message_label
    game["score_label"] = score_label

def isCorrect(user_answer, correct_answer, attempt, message_label):
    """Check the answer, show an appropriate message, and return True or False."""
    if user_answer == correct_answer:
        points = getPoints(attempt)
        message_label.config(text="Correct! +" + str(points) + " points", fg="green")
        showImage(correct_image)
        return True
    elif attempt == 1:
        message_label.config(text="Wrong! Try again (" + str(SECOND_TRY_POINTS)
                                  + " points available).", fg="red")
        showImage(wrong_image)
        return False
    else:
        message_label.config(text="Wrong! The answer was " + str(correct_answer), fg="red")
        showImage(wrong_image)
        return False

def displayResults(score, first_try, second_try):
    """Show the final score out of 100, the grade, and ask about playing again."""
    grade = getGrade(score)
    missed = TOTAL_QUESTIONS - first_try - second_try

    clearWindow()
    addTitle("QUIZ COMPLETE!")

    Label(root, text="Score: " + str(score) + " / " + str(MAX_SCORE),
          font=("Arial", 18)).pack(pady=5)
    Label(root, text="Rank: " + grade, font=("Arial", 28, "bold"), fg="blue").pack()
    Label(root, text=COMMENTS[grade], font=("Arial", 13, "italic")).pack(pady=5)

    Label(root, text="Correct on first try: " + str(first_try), font=("Arial", 12)).pack()
    Label(root, text="Correct on second try: " + str(second_try), font=("Arial", 12)).pack()
    Label(root, text="Missed: " + str(missed), font=("Arial", 12)).pack()

    Label(root, text="Would you like to play again?", font=("Arial", 14)).pack(pady=15)
    frame = Frame(root)
    frame.pack()
    Button(frame, text="Yes", width=10, command=displayMenu).pack(side=LEFT, padx=8)
    Button(frame, text="No", width=10, command=root.destroy).pack(side=LEFT, padx=8)

def calculateAnswer(num1, operation, num2):
    """Return the correct answer to the problem."""
    if operation == "+":
        return num1 + num2
    else:
        return num1 - num2

def getPoints(attempt):
    """Return the points for a correct answer: 10 on the first try, 5 on the second."""
    if attempt == 1:
        return FIRST_TRY_POINTS
    else:
        return SECOND_TRY_POINTS

def getGrade(score):
    """Convert a score out of 100 into a grade."""
    if score > 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    elif score >= 50:
        return "D"
    else:
        return "F"

def startQuiz():
    """Reset the game using the chosen difficulty and ask the first question."""
    game["level"] = level_var.get()
    game["score"] = 0
    game["question"] = 0
    game["first_try"] = 0
    game["second_try"] = 0
    nextQuestion()

def nextQuestion():
    """Make up a new question and show it, or show the results after the last one."""
    if game["question"] >= TOTAL_QUESTIONS:
        displayResults(game["score"], game["first_try"], game["second_try"])
        return

    game["question"] = game["question"] + 1
    game["attempt"] = 1

    num1 = randomInt(game["level"])
    num2 = randomInt(game["level"])
    operation = decideOperation()
    game["correct_answer"] = calculateAnswer(num1, operation, num2)

    displayProblem(num1, operation, num2, game["question"], game["score"])

def checkAnswer():
    """Read the typed answer, check it, and update the score and the screen."""
    entry = game["entry"]
    message_label = game["message_label"]

    try:
        user_answer = int(entry.get())
    except ValueError:
        message_label.config(text="Please type a whole number.", fg="red")
        hideImage()
        entry.focus()
        return                      

    attempt = game["attempt"]
    if isCorrect(user_answer, game["correct_answer"], attempt, message_label):
        game["score"] = game["score"] + getPoints(attempt)
        if attempt == 1:
            game["first_try"] = game["first_try"] + 1
        else:
            game["second_try"] = game["second_try"] + 1
        game["score_label"].config(text="Score: " + str(game["score"]))
        pauseThenContinue(DELAY_CORRECT)
    elif attempt == 1:
        game["attempt"] = 2         
        entry.delete(0, END)
        entry.focus()
    else:
        pauseThenContinue(DELAY_WRONG)

def pauseThenContinue(delay):
    """Lock the input for a moment so the message can be read, then move on."""
    game["submit_button"].config(state="disabled")
    game["entry"].config(state="disabled")
    root.after(delay, nextQuestion)

displayMenu()
root.mainloop()