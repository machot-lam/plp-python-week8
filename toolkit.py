import random

 # This tool lets the users guess the secret number and give hints until they get it right.
def number_guessing_game():
    secret = random.randint(1, 10)
    print("\\nGuess a number from 1 to 10.")
    while True:
        try:
            guess = int(input("Your guess: "))
            if guess == secret:
                print("Correct! You guessed it.")
                break
            elif guess < secret:
                print("Too low. Try again.")
            else:
                print("Too high. Try again.")
        except ValueError:
            print("Please enter a whole number.")

 # This tool performs addition, subtration, multiplication, or division on two numbers.
def simple_calculator():
    try:
        first = float(input("Enter the first number: "))
        operation = input("Choose an operation (+, -, *, /): ")
        second = float(input("Enter the second number: "))
        if operation == "+":
            result = first + second
        elif operation == "-":
            result = first - second
        elif operation == "*":
            result = first * second
        elif operation == "/":
            if second == 0:
                print("You cannot divide by zero.")
                return
            result = first / second
        else:
            print("Please choose +, -, *, or /.")
            return
        print(f"Result: {result}")
    except ValueError:
        print("Please enter valid numbers.")

 # This tool add, view, and remove tasks from a changing list.
def todo_list():
    tasks = []
    while True:
        print("\\nTo-Do List: 1. Add task  2. View tasks  3. Back to menu")
        choice = input("Choose an option (1-3): ")
        if choice == "1":
            task = input("Enter a task: ").strip()
            if task:
                tasks.append(task)
                print("Task added.")
            else:
                print("Task cannot be empty.")
        elif choice == "2":
            if tasks:
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")
            else:
                print("Your task list is empty.")
        elif choice == "3":
            break
        else:
            print("Please choose 1, 2, or 3.")
# This is the main menu; it run tool and repeat until the user chooses quit.
def main():
    while True:
        print("\\n=== TOOLKIT MENU ===")
        print("1. Number-Guessing Game")
        print("2. Simple Calculator")
        print("3. To-Do List")
        print("4. Quit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            number_guessing_game()
        elif choice == "2":
            simple_calculator()
        elif choice == "3":
            todo_list()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Sorry, that choice isn't on the menu. Please enter a number from 1 to 4.")

if __name__ == "__main__":
    main()




