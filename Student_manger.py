from tkinter import *
from tkinter import messagebox, simpledialog

students = []

root = Tk()
root.title("student manager")
root.geometry("700x500")
root.resizable(0, 0)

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
    output.insert(END, message)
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

    if len(matches) == 0:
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

    if item == 1:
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


mylabel = Label(root, text="STUDENT MANAGER", bg="yellow", font=("Arial", 20), fg="blue")
mylabel.pack(pady=10)

button_frame = Frame(root)
button_frame.pack(pady=5)
mybutton1 = Button(button_frame, text="1. View all student records", width=38, command=viewAll)
mybutton1.grid(row=0, column=0, padx=3, pady=3)
mybutton2 = Button(button_frame, text="2. View individual student record", width=38, command=viewOne)
mybutton2.grid(row=0, column=1, padx=3, pady=3)
mybutton3 = Button(button_frame, text="3. Show student with highest total score", width=38, command=showHighest)
mybutton3.grid(row=1, column=0, padx=3, pady=3)
mybutton4 = Button(button_frame, text="4. Show student with lowest total score", width=38, command=showLowest)
mybutton4.grid(row=1, column=1, padx=3, pady=3)
mybutton5 = Button(button_frame, text="5. Sort student records", width=38, command=sortStudents)
mybutton5.grid(row=2, column=0, padx=3, pady=3)
mybutton6 = Button(button_frame, text="6. Add a student record", width=38, command=addStudent)
mybutton6.grid(row=2, column=1, padx=3, pady=3)
mybutton7 = Button(button_frame, text="7. Delete a student record", width=38, command=deleteStudent)
mybutton7.grid(row=3, column=0, padx=3, pady=3)
mybutton8 = Button(button_frame, text="8. Update a student's record", width=38, command=updateStudent)
mybutton8.grid(row=3, column=1, padx=3, pady=3)

text_frame = Frame(root)
text_frame.pack(pady=5)
scrollbar = Scrollbar(text_frame)
scrollbar.pack(side=RIGHT, fill=Y)
output = Text(text_frame, width=80, height=15, state="disabled", yscrollcommand=scrollbar.set)
output.pack(side=LEFT)
scrollbar.config(command=output.yview)

loadStudents()
if len(students) > 0:
    showText("Loaded " + str(len(students)) + " students. Choose an option above.")
else:
    showText("Could not find studentMarks.txt.\nPut it in the same folder as this program.")

root.mainloop()