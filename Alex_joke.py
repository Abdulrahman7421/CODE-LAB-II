from tkinter import *

jokes = []
current_punchline = ""

root = Tk()
root.title("joke assistant")
root.geometry("400x400")
root.resizable(0, 0)


def loadJokes():
    try:
        file = open("randomjokes.txt")
        for line in file:
            if "?" in line:
                jokes.append(line)
        file.close()
    except FileNotFoundError:
        pass


def tellJoke(): # I have taken help from AI for this part.
    global current_punchline

    if len(jokes) == 0:
        mylabel.config(text="Could not find randomjokes.txt")
        return

    # random number from 0 up to the number of jokes (uses Tk's own random)
    number = int(float(root.tk.eval("expr rand()")) * len(jokes))

    line = jokes[number].strip().lstrip("- ")
    parts = line.split("?", 1)
    mylabel.config(text=parts[0] + "?")
    current_punchline = parts[1].strip()

    mylabel2.config(text="")
    mybutton2.config(state="normal")
    mybutton3.config(state="normal")
#___________________________________________________________________________________________

def showPunchline():
    mylabel2.config(text=current_punchline)


mybutton1 = Button(root, text="Alexa tell me a Joke", command=tellJoke)
mybutton1.pack(pady=10)

mylabel = Label(root, text="", bg="yellow", font=("Arial", 16), fg="blue",
                width=30, height=3, wraplength=360)
mylabel.pack(pady=5)

mybutton2 = Button(root, text="Show Punchline", command=showPunchline, state="disabled")
mybutton2.pack(pady=5)

mylabel2 = Label(root, text="", bg="yellow", font=("Arial", 16), fg="blue",
                 width=30, height=3, wraplength=360)
mylabel2.pack(pady=5)

mybutton3 = Button(root, text="Next Joke", command=tellJoke, state="disabled")
mybutton3.pack(pady=5)

mybutton4 = Button(root, text="Quit", command=root.destroy)
mybutton4.pack(pady=5)

loadJokes()
root.mainloop()