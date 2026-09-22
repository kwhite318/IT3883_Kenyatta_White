# Program Name: Assignment1.py
# Course: IT3883/Section W01
# Student Name: Kenyatta White
# Assignment Number: 1
# Due Date: 09/22/2026

# Purpose: This program displays a text-based menu that manages an input
#          buffer. The user can append text to the buffer, clear it,
#          display it, or exit.
# resources used to complete the assignment:
# -Module 1-1 and 1-2 slides (input(), print(), if-elif-else, while loops, lists and the append() method)
# -For functions:https://docs.python.org/3/tutorial/controlflow.html#defining-functions
# -For exceptions (try/except ValueError): https://docs.python.org/3/tutorial/errors.html#handling-exceptions
# -On os.system() and os.name ( to clear the screen): https://docs.python.org/3/library/os.html


import os
#
# clear_screen() Clears the terminal window. Windows uses the "cls" command while macOS and Linux use "clear", so os.name is checked to pick the right one
def clear_screen():
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")


#
# pause() waits for the user to press Enter. Without this, the screen would be cleared immediately and the user
# wouldn't see the result of their choice
#
def pause():
    input("\nPress Enter to return to the menu...")


#
# display_menu() prints the four menu options for the user to choose from.
#
def display_menu():
    print("========== INPUT BUFFER MENU ==========")
    print("  1. Append data to the input buffer")
    print("  2. Clear the input buffer")
    print("  3. Display the input buffer")
    print("  4. Exit the program")
    print("=======================================")


#
# get_choice() asks the user for a menu choice and converts it to an integer with int().
# If the user types something that is not a whole number (like "abc"),
# int() raises a ValueError. The try/except catches that error so the program does not crash, and
#returns 0 so it is treated as an invalid choice
#
def get_choice():
    try:
        return int(input("Enter your choice (1-4): "))
    except ValueError:
        return 0


#
# append_data(buffer)
# prompts the user for a string and adds it to the end of the buffer list
# using append(). Because lists are mutable the change made here is also
# seen by the main program so nothing needs to be returned.
#
def append_data(buffer):
    new_text = input("Enter text to append: ")
    buffer.append(new_text)
    print("Your text was added to the buffer.")


#
# clear_buffer(buffer) removes every entry from the buffer list with the clear() method. This
#empties the same list the main program uses
def clear_buffer(buffer):
    buffer.clear()
    print("The input buffer has been cleared.")


#
# display_buffer(buffer) prints each entry in the buffer on its own line with a number in front of
# it. If the list is empty a message is shown. enumerate() gives both the position and the text
# start=1 makes the numbering begin at 1 instead of 0.
#
def display_buffer(buffer):
    if len(buffer) == 0:
        print("The input buffer is currently empty.")
    else:
        print("Current input buffer contents:")
        for entry_number, entry in enumerate(buffer, start=1):
            print(f"  {entry_number}. {entry}")


# The buffer list is created here and passed to the other functions. The choice variable is set to 0 before the loop so the while
#condition has a value to check the first time. The loop keeps running until the user enters #4.

def main():
    buffer = []
    choice = 0

    while choice != 4:
        clear_screen()
        display_menu()
        choice = get_choice()

        # Call the function that matches the user's choice
        if choice == 1:
            append_data(buffer)
            pause()
        elif choice == 2:
            clear_buffer(buffer)
            pause()
        elif choice == 3:
            display_buffer(buffer)
            pause()
        elif choice == 4:
            print("Exiting the program. Goodbye!")
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")
            pause()


if __name__ == "__main__":
    main()
