from tkinter import *
from tkinter import messagebox
import random

words = {
    # Maharashtra
    "MAHABALESHWAR": "Famous hill station in Satara",
    "LONAVALA": "Waterfalls and chikki famous place",
    "MUMBAI": "Financial capital of India",
    "PUNE": "Oxford of the East",
    "SHIRDI": "Sai Baba temple town",
    "AJANTA": "Ancient caves",
    "ELLORA": "Rock-cut caves heritage",
    "ALIBAG": "Beach near Mumbai",  
    "TARKARLI": "Scuba diving place",
    "RAIGAD": "Shivaji Maharaj fort",

    # India
    "DELHI": "Capital of India",
    "JAIPUR": "Pink City",
    "AGRA": "Taj Mahal city",
    "GOA": "Beaches and tourism",
    "KERALA": "God's Own Country",
    "VARANASI": "Spiritual city",
    "MANALI": "Snow destination",
    "SHIMLA": "Hill station",

    # World
    "PARIS": "City of Love",
    "LONDON": "UK capital",
    "DUBAI": "Burj Khalifa city",
    "NEWYORK": "Big Apple",
    "TOKYO": "Japan capital",
    "SWITZERLAND": "Alps country",
    "MALDIVES": "Island paradise"
}

# Game setup
word = random.choice(list(words.keys()))
hint = words[word]

guessed_letters = []
attempts = 6

# Update display word
def update_word():
    display = ""

    for letter in word:
        if letter in guessed_letters:
            display += letter + " "
        else:
            display += "_ "

    word_label.config(text=display)

    # Win condition
    if all(letter in guessed_letters for letter in word):
        messagebox.showinfo("🎉 Winner", f"You guessed it!\nPlace: {word}")
        root.destroy()

# Guess logic
def guess_letter():
    global attempts

    letter = entry.get().upper()
    entry.delete(0, END)

    if len(letter) != 1 or not letter.isalpha():
        messagebox.showwarning("Invalid", "Enter only one letter")
        return

    if letter in guessed_letters:
        messagebox.showinfo("Info", "Already guessed")
        return

    guessed_letters.append(letter)

    if letter not in word:
        attempts -= 1
        attempts_label.config(text=f"Attempts Left: {attempts}")

    update_word()

    if attempts == 0:
        messagebox.showerror("Game Over", f"You lost!\nAnswer: {word}")
        root.destroy()

# Show hint
def show_hint():
    messagebox.showinfo("Hint", hint)

# Exit game
def exit_game():
    root.destroy()

# GUI WINDOW
root = Tk()
root.title("🌍 Travel Explorer Hangman")
root.geometry("650x500")
root.config(bg="lightblue")

# Title
Label(
    root,
    text="🌍 Travel Explorer Hangman 🌍",
    font=("Arial", 22, "bold"),
    bg="lightblue",
    fg="darkblue"
).pack(pady=20)

# Word display
word_label = Label(
    root,
    text="",
    font=("Arial", 28, "bold"),
    bg="lightblue"
)
word_label.pack(pady=30)

update_word()

# Input box
entry = Entry(root, font=("Arial", 18), width=5, justify="center")
entry.pack(pady=10)

# Buttons
Button(
    root,
    text="Guess Letter",
    font=("Arial", 14, "bold"),
    bg="navy",
    fg="white",
    command=guess_letter
).pack(pady=10)

Button(
    root,
    text="Show Hint",
    font=("Arial", 14, "bold"),
    bg="green",
    fg="white",
    command=show_hint
).pack(pady=10)

# Attempts
attempts_label = Label(
    root,
    text=f"Attempts Left: {attempts}",
    font=("Arial", 16, "bold"),
    bg="lightblue",
    fg="red"
)
attempts_label.pack(pady=20)

# Exit button
Button(
    root,
    text="Exit Game",
    font=("Arial", 12, "bold"),
    bg="black",
    fg="white",
    command=exit_game
).pack(pady=10)

root.mainloop()