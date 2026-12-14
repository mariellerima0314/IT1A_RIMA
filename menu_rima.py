# Input User's Name
name = input("Enter Name: --> ").strip()
greeting = f"Hello {name.title()}!!!"
print(greeting)
print()

# MAIN TOPICS
definitions = {
    "print statements": "In Python, a print() statement (technically a built-in function) displays text, numbers, variables, \nor other values on the screen—usually in the terminal, console, or output pane.",  
    "variables": "In Python, a variable is a named label that points to a value stored in memory—like a sticky note or \ntag attached to data so you can reuse, update, or pass it around your code.",  
    "operators": "In Python, operators are special symbols or keywords that perform operations on values and variables \n(called operands)—such as doing math, comparing values, or combining \nTrue/False conditions.",  
    "conditionals": "In Python, conditionals (if, elif, else) let your program make decisions and run different blocks \nof code depending on whether a condition evaluates to True or False.",  
    "loops": "In Python, loops (for and while) let you repeat a block of code automatically without writing it over and over.",  
    "lists": "In Python, a list is an ordered, changeable collection of items wrapped in square brackets [] \nand separated by commas. Lists can hold strings, numbers, booleans, or \neven mixed data types, and they allow duplicate values.",  
    "functions": "In Python, a function is a reusable, named block of code defined with the \ndef keyword that runs only when called. Functions keep your code organized, prevent repetition, \nand break complex programs into smaller, easier-to-read pieces."  
}

# SUBTOPICS (Samples)
examples = {
    "print statements": 'print("Hello, World!")\nprint("Score:", 100)',
    "variables": 'player = "Ada"\nscore = 50\nprint(player, score)',
    "operators": 'x = 10 + 5       # 15\nis_big = x > 12  # True',
    "conditionals": 'age = 18\nif age >= 18:\n    print("Adult")\nelse:\n    print("Minor")',
    "loops": 'for i in range(3):\n    print("Count:", i)',
    "lists": 'fruits = ["apple", "banana", "mango"]\nfruits.append("orange")\nprint(fruits[0])  # apple',
    "functions": 'def greet(user):\n    return f"Hi, {user}!"\n\nprint(greet("Ada"))'
}

def show_topic(title, key):
    print(f"\n=== {title} ===\n")
    print("Definition:")
    print(definitions[key])
    print("\nExample:")
    print(examples[key])
    input("\n---Enter to return to the Main Topics---")

# Loop so the user can keep exploring topics
while True:
    print("\n---Python Fundamentals---")
    print("• Print Statements")
    print("• Variables")
    print("• Operators")
    print("• Conditionals")
    print("• Loops")
    print("• Lists")
    print("• Functions")
    print("Enter: Exit")

    topic = input("\nChoose one topic above you would like to know: ").strip().title()

    # Separate if/elif branch for each topic
    if topic == "Print Statements":
        show_topic("Print Statements", "print statements")
    elif topic == "Variables":
        show_topic("Variables", "variables")
    elif topic == "Operators":
        show_topic("Operators", "operators")
    elif topic == "Conditionals":
        show_topic("Conditionals", "conditionals")
    elif topic == "Loops":
        show_topic("Loops", "loops")
    elif topic == "Lists":
        show_topic("Lists", "lists")
    elif topic == "Functions":
        show_topic("Functions", "functions")
    elif topic == "Exit":
        print(f"Goodbye!, {name.title()}!!!")
        break
    else:
        print("TOPIC NOT FOUND.")
