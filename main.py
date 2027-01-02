
import sqlite3
import hashlib

# Database connection
conn = sqlite3.connect("cogniflow_v2.db")
cursor = conn.cursor()

# Create students table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    password_hash TEXT NOT NULL
)
""")

# Create progress table
cursor.execute("""
CREATE TABLE IF NOT EXISTS progress (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    email TEXT NOT NULL,
    score INTEGER NOT NULL
)
""")

conn.commit()


def register_student():
    print("\n--- STUDENT REGISTRATION ---")

    name = input("Enter Name: ")
    email = input("Enter Email: ")
    password = input("Create Password: ")   
    name = name.strip()
    email = email.strip().lower()

    if not name or "@" not in email or len(password) < 6:
        print("\nInvalid details! Password must be at least 6 characters.")
        return
        

    password_hash = hashlib.sha256(
        password.encode()
    ).hexdigest()

    try:
        cursor.execute(
            "INSERT INTO students (name, email, password_hash) VALUES (?, ?, ?)",
            (name, email, password_hash)
        )

        conn.commit()
        print("\nRegistration Successful!")

    except sqlite3.IntegrityError:
        print("\nEmail already registered!")


def start_learning():
    while True:
        print("\n===== PYTHON LEARNING =====")
        print("1. Introduction to Python")
        print("2. Variables")
        print("3. Data Types")
        print("4. If-Else Statements")
        print("5. Loops")
        print("6. Back to Dashboard")

        choice = input("Select a lesson: ")

        if choice == "1":
            print("\nINTRODUCTION TO PYTHON")
            print("Python is a popular programming language.")
            print("It is easy to learn and understand.")

        elif choice == "2":
            print("\nVARIABLES")
            print("Variables store data values.")
            print('Example: name = "Shruti"')

        elif choice == "3":
            print("\nDATA TYPES")
            print("int - Integer numbers")
            print("float - Decimal numbers")
            print("str - Text")
            print("bool - True or False")

        elif choice == "4":
            print("\nIF-ELSE STATEMENTS")
            print("If-else is used for decision making.")
            print("Example: if marks >= 40:")

        elif choice == "5":
            print("\nLOOPS")
            print("Loops repeat a block of code.")
            print("Python has for loop and while loop.")

        elif choice == "6":
            break

        else:
            print("Invalid lesson choice!")


def take_quiz(email):
    score = 0

    questions = [
        ("Which language are we using?",
         ["Java", "Python", "C++", "HTML"], "2"),

        ("Which function displays output?",
         ["input()", "print()", "int()", "float()"], "2"),

        ("Which symbol is used for comments?",
         ["#", "@", "&", "$"], "1"),

        ("Which data type stores text?",
         ["int", "float", "str", "bool"], "3"),

        ("Which keyword is used for conditions?",
         ["if", "print", "input", "import"], "1")
    ]

    print("\n===== PYTHON QUIZ =====")

    for i, question in enumerate(questions, 1):
        print(f"\nQ{i}. {question[0]}")

        for j, option in enumerate(question[1], 1):
            print(f"{j}. {option}")

        answer = input("Enter answer (1-4): ")

        if answer == question[2]:
            score += 1

    print("\n===== QUIZ RESULT =====")
    print("Your Score:", score, "/ 5")

    cursor.execute(
        "INSERT INTO progress (email, score) VALUES (?, ?)",
        (email, score)
    )

    conn.commit()

    print("Your score has been saved!")


def view_progress(email):
    cursor.execute(
        "SELECT score FROM progress WHERE email = ?",
        (email,)
    )

    results = cursor.fetchall()

    print("\n===== YOUR PROGRESS =====")

    if results:
        for i, result in enumerate(results, 1):
            print(f"Quiz {i}: {result[0]} / 5")
    else:
        print("No quiz progress found.")


def student_dashboard(email, name):
    while True:
        print("\n===== STUDENT DASHBOARD =====")
        print("1. Start Learning")
        print("2. Take Quiz")
        print("3. View Progress")
        print("4. Logout")

        dashboard_choice = input("Enter your choice: ")

        if dashboard_choice == "1":
            start_learning()

        elif dashboard_choice == "2":
            take_quiz(email)

        elif dashboard_choice == "3":
            view_progress(email)

        elif dashboard_choice == "4":
            print("\nLogout Successful!")
            print("Thank you for using CogniFlow AI!")
            break

        else:
            print("Invalid dashboard choice!")


def student_login():
    print("\n--- STUDENT LOGIN ---")

    email = input("Enter Email: ")
    password = input("Enter Password: ")    
    email = email.strip().lower()

    password_hash = hashlib.sha256(
        password.encode()
    ).hexdigest()

    cursor.execute(
        "SELECT name FROM students WHERE email = ? AND password_hash = ?",
        (email, password_hash)
    )

    student = cursor.fetchone()

    if student:
        print("\nLogin Successful!")
        print("Welcome", student[0])

        student_dashboard(email, student[0])

    else:
        print("\nInvalid Email or Password!")


# Main program
try:
    while True:
        print("\n===== COGNIFLOW AI =====")
        print("1. Student Registration")
        print("2. Student Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_student()

        elif choice == "2":
            student_login()

        elif choice == "3":
            print("\nThank you for using CogniFlow AI!")
            break

        else:
            print("Invalid choice!")

finally:
    conn.close()
    print("\nDatabase connection closed.")
