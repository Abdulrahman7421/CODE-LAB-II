from tkinter import *

jokes = []
current_punchline = ""
button_colors = {}

root = Tk()
root.title("Joke Assistant")
root.geometry("420x620")
root.resizable(0, 0)
root.config(bg="#EEF2F6")

app_icon = None
try:
    app_icon = PhotoImage(file="joke_icon.png")
    root.iconphoto(True, app_icon)
except TclError:
    pass


def loadJokes(): # We load the jokes from the text file and store them in a list.
    try:
        file = open("randomjokes.txt")
        for line in file:
            if "?" in line:
                jokes.append(line)
        file.close()
    except FileNotFoundError:
        pass


def onEnter(button): # We change the button color when the mouse hovers over it.
    if str(button["state"]) == "normal":
        button.config(bg=button_colors[button][1])


def onLeave(button):
    if str(button["state"]) == "normal":
        button.config(bg=button_colors[button][0])


def makeButton(parent, text, command, bg, hover, fg="white", size=12, state="normal"):
    button = Button(parent, text=text, command=command, bg=bg, fg=fg,
                    activebackground=hover, activeforeground=fg,
                    disabledforeground="#9AA5B1", font=("Arial", size, "bold"),
                    relief="flat", bd=0, padx=14, pady=9, cursor="hand2")
    button_colors[button] = (bg, hover, fg)
    button.bind("<Enter>", lambda event: onEnter(button))
    button.bind("<Leave>", lambda event: onLeave(button))
    if state == "disabled":
        disableButton(button)
    return button


def enableButton(button):
    button.config(state="normal", bg=button_colors[button][0],
                  fg=button_colors[button][2], cursor="hand2")


def disableButton(button):
    button.config(state="disabled", bg="#D5DBE1", cursor="arrow")


def makeCard(parent, caption, accent, placeholder): # We create a card to display the joke question and punchline.
    outer = Frame(parent, bg=accent)
    outer.pack(fill=X, padx=25, pady=8)

    inner = Frame(outer, bg="white")
    inner.pack(fill=X, padx=(5, 0))

    Label(inner, text=caption, bg="white", fg=accent,
          font=("Arial", 9, "bold"), anchor="w").pack(fill=X, padx=15, pady=(10, 0))

    text_label = Label(inner, text=placeholder, bg="white", fg="#6B7785",
                       font=("Arial", 15), wraplength=330, justify="left",
                       anchor="w", height=3)
    text_label.pack(fill=X, padx=15, pady=(2, 12))
    return text_label


def tellJoke(): # We select a random joke from the list and display it on the screen.
    global current_punchline

    if len(jokes) == 0:
        mylabel.config(text="Could not find randomjokes.txt", fg="#D9534F")
        return

    number = int(float(root.tk.eval("expr rand()")) * len(jokes))

    line = jokes[number].strip().lstrip("- ")
    parts = line.split("?", 1)
    mylabel.config(text=parts[0] + "?", fg="#232F3E")
    current_punchline = parts[1].strip()

    mylabel2.config(text="Tap 'Show Punchline' to reveal it...", fg="#6B7785",
                    font=("Arial", 15, "italic"))
    enableButton(mybutton2)
    enableButton(mybutton3)


def showPunchline():
    mylabel2.config(text=current_punchline, fg="#232F3E", font=("Arial", 15, "bold"))


header = Frame(root, bg="white")
header.pack(fill=X)

if app_icon is not None: # We add the app icon to the header of the window.
    logo = app_icon.subsample(2, 2)
    logo_label = Label(header, image=logo, bg="white")
    logo_label.image = logo
    logo_label.pack(side=LEFT, padx=(20, 10), pady=12)

title_box = Frame(header, bg="white")
title_box.pack(side=LEFT, pady=12)
Label(title_box, text="Joke Assistant", bg="white", fg="#232F3E",
      font=("Arial", 22, "bold")).pack(anchor="w")
Label(title_box, text="Your personal comedian", bg="white", fg="#6B7785",
      font=("Arial", 11)).pack(anchor="w")

Frame(root, bg="#00A8E1", height=4).pack(fill=X)

mybutton1 = makeButton(root, "Alexa, tell me a joke", tellJoke, "#232F3E", "#3A4A5E", size=14)
mybutton1.pack(fill=X, padx=25, pady=(25, 15))

mylabel = makeCard(root, "THE QUESTION", "#00A8E1", "Press the button above to hear a joke!")
mylabel2 = makeCard(root, "THE PUNCHLINE", "#FF9900", "")

button_row = Frame(root, bg="#EEF2F6")
button_row.pack(fill=X, padx=25, pady=(10, 0))
button_row.columnconfigure(0, weight=1)
button_row.columnconfigure(1, weight=1)

mybutton2 = makeButton(button_row, "Show Punchline", showPunchline,
                       "#FF9900", "#E68A00", fg="#232F3E", state="disabled")
mybutton2.grid(row=0, column=0, sticky="ew", padx=(0, 6))

mybutton3 = makeButton(button_row, "Next Joke", tellJoke,
                       "#00A8E1", "#0090C3", state="disabled")
mybutton3.grid(row=0, column=1, sticky="ew", padx=(6, 0))

mybutton4 = makeButton(root, "Quit", root.destroy, "#D9534F", "#C0413D", size=11)
mybutton4.pack(side=BOTTOM, fill=X, padx=25, pady=20)

loadJokes()
root.mainloop()