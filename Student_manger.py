from tkinter import *
from tkinter import messagebox, simpledialog

students = []

root = Tk()
root.title("student manager")
root.geometry("780x700")
root.resizable(0, 0)
root.config(bg="#F1F8F7")

app_icon = None
try:
    app_icon = PhotoImage(file="student_icon.png")# We use the icon for the windows
    root.iconphoto(True, app_icon)
except TclError:
    pass



def loadStudents():
    try:
        file = open("studentMarks.txt")
    except FileNotFoundError:
        return

    lines = file.read().splitlines()
    file.close()

    
    for line in lines[1:]:
        parts = line.split(",")
        if len(parts) == 6:
            try:
                students.append([int(parts[0]), parts[1].strip(), int(parts[2]),
                                 int(parts[3]), int(parts[4]), int(parts[5])])
            except ValueError:
                pass                          

def saveStudents(): # We save the student data to a text file.
    
    file = open("studentMarks.txt", "w")
    file.write(str(len(students)) + "\n")
    for s in students:
        file.write(str(s[0]) + "," + s[1] + "," + str(s[2]) + "," + str(s[3]) + ","
                   + str(s[4]) + "," + str(s[5]) + "\n")
    file.close()



def getPercent(student):
    total = student[2] + student[3] + student[4] + student[5]
    return total / 160 * 100


def getGrade(percent):
    if percent >= 70:
        return "A"
    elif percent >= 60:
        return "B"
    elif percent >= 50:
        return "C"
    elif percent >= 40:
        return "D"
    else:
        return "F"


def formatStudent(student):
    percent = getPercent(student)
    text = "Name: " + student[1] + "\n"
    text = text + "Student Number: " + str(student[0]) + "\n"
    text = text + "Total Coursework Mark: " + str(student[2] + student[3] + student[4]) + " / 60\n"
    text = text + "Exam Mark: " + str(student[5]) + " / 100\n"
    text = text + "Overall Percentage: " + "%.2f" % percent + "%\n"
    text = text + "Grade: " + getGrade(percent) + "\n"
    return text


def showText(message):
    output.config(state="normal")
    output.delete("1.0", END)
    for line in message.split("\n"):
        tags = ()
        if line.startswith("Name:"):
            tags = ("name",)
        elif line.startswith("Overall Percentage:") or line.startswith("Grade:"):
            tags = ("result",)
        elif line.startswith("-----"):
            tags = ("divider",)
        elif line.startswith("Number of students") or line.startswith("Average percentage"):
            tags = ("summary",)
        elif line.strip() != "" and line.isupper():
            tags = ("heading",)
        output.insert(END, line + "\n", tags)
    output.config(state="disabled")


def dataLoaded():
    if len(students) == 0:
        showText("No student data found.\nMake sure studentMarks.txt is in the same folder as this program.")
        return False
    return True


def showStudents(student_list, heading):
    
    message = heading
    total = 0
    for student in student_list:
        message = message + formatStudent(student) + "-" * 40 + "\n"
        total = total + getPercent(student)

    message = message + "\nNumber of students in the class: " + str(len(student_list)) + "\n"
    message = message + "Average percentage mark: " + "%.2f" % (total / len(student_list)) + "%\n"
    showText(message)


def numberUsed(number):
    for student in students:
        if student[0] == number:
            return True
    return False


def selectStudent(): # We ask the user to select a student by name or number and return the student record.
    
    if not dataLoaded():
        return None

    search = simpledialog.askstring("Select student", "Type the student name or number:")
    if search is None or search.strip() == "":
        return None
    search = search.strip()

    matches = []
    for student in students:
        if search == str(student[0]) or search.lower() in student[1].lower():
            matches.append(student)

    if len(matches) == 0: # We display a message if no student is found or if more than one student matches the search.
        showText("No student found for '" + search + "'.")
        return None
    if len(matches) > 1:
        message = "More than one student matches. Try again with the student number:\n\n"
        for student in matches:
            message = message + str(student[0]) + "   " + student[1] + "\n"
        showText(message)
        return None
    return matches[0]



def viewAll():
    if dataLoaded():
        showStudents(students, "")



def viewOne():
    student = selectStudent()
    if student is not None:
        showText(formatStudent(student))



def showHighest(): # We find the student with the highest overall mark and display their record.
    if dataLoaded():
        best = max(students, key=getPercent)
        showText("HIGHEST OVERALL MARK\n\n" + formatStudent(best))



def showLowest():
    if dataLoaded():
        worst = min(students, key=getPercent)
        showText("LOWEST OVERALL MARK\n\n" + formatStudent(worst))



def sortStudents():
    if not dataLoaded():
        return

    highest_first = messagebox.askyesno("Sort", "Sort from highest to lowest?\n\n"
                                        "Yes = highest first\nNo = lowest first")
    sorted_list = sorted(students, key=getPercent, reverse=highest_first)

    if highest_first:
        heading = "SORTED BY OVERALL MARK (HIGHEST FIRST)\n\n"
    else:
        heading = "SORTED BY OVERALL MARK (LOWEST FIRST)\n\n"
    showStudents(sorted_list, heading)



def addStudent(): # We ask the user for the student details and add them to the list.
    number = simpledialog.askinteger("Add student", "Student number (1000-9999):",
                                     minvalue=1000, maxvalue=9999)
    if number is None:
        return
    if numberUsed(number):
        messagebox.showerror("Error", "That student number is already used.")
        return

    name = simpledialog.askstring("Add student", "Student name:")
    if name is None:
        return
    name = name.replace(",", "").strip()
    if name == "":
        messagebox.showerror("Error", "The name cannot be empty.")
        return

    marks = []
    for i in range(1, 4):
        mark = simpledialog.askinteger("Add student", "Coursework mark " + str(i) + " (0-20):",
                                       minvalue=0, maxvalue=20)
        if mark is None:
            return
        marks.append(mark)

    exam = simpledialog.askinteger("Add student", "Exam mark (0-100):", minvalue=0, maxvalue=100)
    if exam is None:
        return

    student = [number, name, marks[0], marks[1], marks[2], exam]
    students.append(student)
    saveStudents()
    showText("Student added:\n\n" + formatStudent(student))

def deleteStudent():
    student = selectStudent()
    if student is None:
        return

    if messagebox.askyesno("Delete", "Delete " + student[1] + " (" + str(student[0]) + ") from the file?"):
        students.remove(student)
        saveStudents()
        showText("Deleted " + student[1] + " (" + str(student[0]) + ").")

def updateStudent():
    student = selectStudent()
    if student is None:
        return

    item = simpledialog.askinteger("Update student",
                                   "What do you want to change?\n\n"
                                   "1. Student number\n2. Name\n3. Coursework mark 1\n"
                                   "4. Coursework mark 2\n5. Coursework mark 3\n6. Exam mark",
                                   minvalue=1, maxvalue=6)
    if item is None:
        return

    if item == 1: # We ask the user for the new student number and check if it is already used.
        value = simpledialog.askinteger("Update student", "New student number (1000-9999):",
                                        minvalue=1000, maxvalue=9999)
        if value is not None and numberUsed(value):
            messagebox.showerror("Error", "That student number is already used.")
            return
    elif item == 2:
        value = simpledialog.askstring("Update student", "New name:")
        if value is not None:
            value = value.replace(",", "").strip()
            if value == "":
                messagebox.showerror("Error", "The name cannot be empty.")
                return
    elif item == 6:
        value = simpledialog.askinteger("Update student", "New exam mark (0-100):",
                                        minvalue=0, maxvalue=100)
    else:
        value = simpledialog.askinteger("Update student", "New coursework mark (0-20):",
                                        minvalue=0, maxvalue=20)

    if value is None:
        return

    student[item - 1] = value      
    saveStudents()
    showText("Record updated:\n\n" + formatStudent(student))


def makeButton(parent, text, command, bg, hover): # We create a button with a hover effect.
    button = Button(parent, text=text, command=command, bg=bg, fg="white",
                    activebackground=hover, activeforeground="white",
                    font=("Arial", 11, "bold"), relief="flat", bd=0,
                    padx=10, pady=10, cursor="hand2")
    button.bind("<Enter>", lambda event: button.config(bg=hover))
    button.bind("<Leave>", lambda event: button.config(bg=bg))
    return button


header = Frame(root, bg="white")
header.pack(fill=X)

if app_icon is not None: # We add the app icon to the header of the window.
    logo = app_icon.subsample(2, 2)
    logo_label = Label(header, image=logo, bg="white")
    logo_label.image = logo
    logo_label.pack(side=LEFT, padx=(25, 12), pady=10)

title_box = Frame(header, bg="white") # We create a box to hold the title and subtitle of the program.
title_box.pack(side=LEFT, pady=10)
mylabel = Label(title_box, text="STUDENT MANAGER", bg="white", font=("Arial", 24, "bold"), fg="#00574B")
mylabel.pack(anchor="w")
Label(title_box, text="View, sort and manage student marks", bg="white",
      font=("Arial", 11), fg="#6B7785").pack(anchor="w")

Frame(root, bg="#26A69A", height=4).pack(fill=X) # We add a thin accent line below the header.

button_frame = Frame(root, bg="#F1F8F7")
button_frame.pack(fill=X, padx=25, pady=(18, 8))
button_frame.columnconfigure(0, weight=1)
button_frame.columnconfigure(1, weight=1)

mybutton1 = makeButton(button_frame, "1. View all student records", viewAll, "#00695C", "#004D40")
mybutton1.grid(row=0, column=0, sticky="ew", padx=4, pady=4)
mybutton2 = makeButton(button_frame, "2. View individual student record", viewOne, "#00695C", "#004D40")
mybutton2.grid(row=0, column=1, sticky="ew", padx=4, pady=4)
mybutton3 = makeButton(button_frame, "3. Show student with highest total score", showHighest, "#00897B", "#00796B")
mybutton3.grid(row=1, column=0, sticky="ew", padx=4, pady=4)
mybutton4 = makeButton(button_frame, "4. Show student with lowest total score", showLowest, "#00897B", "#00796B")
mybutton4.grid(row=1, column=1, sticky="ew", padx=4, pady=4)
mybutton5 = makeButton(button_frame, "5. Sort student records", sortStudents, "#00897B", "#00796B")
mybutton5.grid(row=2, column=0, sticky="ew", padx=4, pady=4)
mybutton6 = makeButton(button_frame, "6. Add a student record", addStudent, "#2E7D32", "#1B5E20")
mybutton6.grid(row=2, column=1, sticky="ew", padx=4, pady=4)
mybutton7 = makeButton(button_frame, "7. Delete a student record", deleteStudent, "#C62828", "#B71C1C")
mybutton7.grid(row=3, column=0, sticky="ew", padx=4, pady=4)
mybutton8 = makeButton(button_frame, "8. Update a student's record", updateStudent, "#EF6C00", "#E65100")
mybutton8.grid(row=3, column=1, sticky="ew", padx=4, pady=4)

Label(root, text="RESULTS", bg="#F1F8F7", fg="#00695C",
      font=("Arial", 10, "bold")).pack(anchor="w", padx=29, pady=(10, 2))

text_frame = Frame(root, bg="white", highlightbackground="#B2DFDB", highlightthickness=2)
text_frame.pack(fill=BOTH, expand=True, padx=29, pady=(0, 20))
scrollbar = Scrollbar(text_frame)
scrollbar.pack(side=RIGHT, fill=Y)
output = Text(text_frame, state="disabled", yscrollcommand=scrollbar.set,
              bg="white", fg="#232F3E", font=("Arial", 12), relief="flat",
              padx=15, pady=10, spacing1=2, spacing3=2, wrap="word")
output.pack(side=LEFT, fill=BOTH, expand=True)
scrollbar.config(command=output.yview)

output.tag_config("heading", font=("Arial", 13, "bold"), foreground="#00695C")
output.tag_config("name", font=("Arial", 13, "bold"), foreground="#00574B")
output.tag_config("result", font=("Arial", 12, "bold"), foreground="#EF6C00")
output.tag_config("divider", foreground="#B0BEC5")
output.tag_config("summary", font=("Arial", 12, "bold"), foreground="#00695C")

loadStudents() # We load the student data from the text file when the program starts.
if len(students) > 0:
    showText("Loaded " + str(len(students)) + " students. Choose an option above.")
else:
    showText("Could not find studentMarks.txt.\nPut it in the same folder as this program.")

root.mainloop()