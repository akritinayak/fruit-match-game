
from tkinter import *
import random
from tkinter import messagebox

# Create the main window
root = Tk()
root.title('Fruit Match Game!')
root.geometry("760x550")

# Set winner counter to 0
winner = 0

# List of fruits
fruits = [
    ['Apple', 'Apple'],
    ['Banana', 'Banana'],
    ['Mango', 'Mango'],
    ['Orange', 'Orange'],
    ['Grapes', 'Grapes'],
    ['Watermelon', 'Watermelon'],
    ['Pineapple', 'Pineapple'],
    ['Strawberry', 'Strawberry'],
    ['Papaya', 'Papaya'],
    ['Kiwi', 'Kiwi'],
    ['Cherry', 'Cherry'],
    ['Peach', 'Peach'],
    ['Guava', 'Guava'],
    ['Pomegranate', 'Pomegranate'],
    ['Blueberry', 'Blueberry'],
    ['Pear', 'Pear']
]

# Extract fruit names from the list
def Extract(matches):
    return [item[0] for item in matches]

# Select 8 random fruits and duplicate them
matches = Extract(random.sample(fruits, k=8)) * 2

# Shuffle the fruits
random.shuffle(matches)

# Create button frame
my_frame = Frame(root)
my_frame.pack(pady=10)

# Define variables
count = 0
answer_list = []
answer_dict = {}

# List of all buttons
button_list = []

# Reset the game
def reset():
    global matches, winner, count, answer_list, answer_dict

    winner = 0
    count = 0
    answer_list = []
    answer_dict = {}

    # Select new random fruits
    matches = Extract(random.sample(fruits, k=8)) * 2

    # Shuffle the fruits
    random.shuffle(matches)

    # Reset label
    my_label.config(text="")

    # Reset all tiles
    for button in button_list:
        button.config(
            text=" ",
            bg="SystemButtonFace",
            state="normal"
        )


# Create winner function
def win():
    my_label.config(text="CONGRATULATIONS! YOU WIN!!!")

    for button in button_list:
        button.config(bg="yellow")


# Function for clicking buttons
def button_click(b, number):
    global count, answer_list, answer_dict, winner

    if b["text"] == ' ' and count < 2:

        # Display the fruit
        b["text"] = matches[number]

        # Add number to answer list
        answer_list.append(number)

        # Add button and number to answer dictionary
        answer_dict[b] = matches[number]

        # Increment counter
        count += 1

    # Check whether two tiles have been selected
    if len(answer_list) == 2:

        if matches[answer_list[0]] == matches[answer_list[1]]:

            my_label.config(text="MATCH FOUND!")

            # Disable matched tiles
            for key in answer_dict:
                key["state"] = "disabled"

            count = 0
            answer_list = []
            answer_dict = {}

            # Increment winner counter
            winner += 1

            # Check if all 8 pairs are matched
            if winner == 8:
                win()

        else:
            my_label.config(text="NOT A MATCH!")

            count = 0
            answer_list = []

            # Show pop-up message
            messagebox.showinfo(
                "TRY AGAIN!",
                "These fruits don't match!"
            )

            # Hide unmatched fruits
            for key in answer_dict:
                key["text"] = " "

            answer_dict = {}


# Create 16 buttons
b0 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
            command=lambda: button_click(b0, 0), relief="groove")
b1 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
            command=lambda: button_click(b1, 1), relief="groove")
b2 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
            command=lambda: button_click(b2, 2), relief="groove")
b3 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
            command=lambda: button_click(b3, 3), relief="groove")

b4 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
            command=lambda: button_click(b4, 4), relief="groove")
b5 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
            command=lambda: button_click(b5, 5), relief="groove")
b6 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
            command=lambda: button_click(b6, 6), relief="groove")
b7 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
            command=lambda: button_click(b7, 7), relief="groove")

b8 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
            command=lambda: button_click(b8, 8), relief="groove")
b9 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
            command=lambda: button_click(b9, 9), relief="groove")
b10 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
             command=lambda: button_click(b10, 10), relief="groove")
b11 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
             command=lambda: button_click(b11, 11), relief="groove")

b12 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
             command=lambda: button_click(b12, 12), relief="groove")
b13 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
             command=lambda: button_click(b13, 13), relief="groove")
b14 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
             command=lambda: button_click(b14, 14), relief="groove")
b15 = Button(my_frame, text=' ', font=("Helvetica", 20), height=3, width=10,
             command=lambda: button_click(b15, 15), relief="groove")


# Store all buttons in a list
button_list = [
    b0, b1, b2, b3,
    b4, b5, b6, b7,
    b8, b9, b10, b11,
    b12, b13, b14, b15
]

# Arrange buttons in a grid
for i, button in enumerate(button_list):
    button.grid(row=i // 4, column=i % 4)

# Create message label
my_label = Label(root, text="", font=("Helvetica", 14))
my_label.pack(pady=20)

# Create Reset button
reset_button = Button(
    root,
    text="RESET GAME",
    font=("Helvetica", 12),
    command=reset
)
reset_button.pack(pady=10)

# Run the game
root.mainloop()
