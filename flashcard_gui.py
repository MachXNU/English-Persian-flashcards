import tkinter as tk
import pandas as pd
import random

def load_flashcards(filename):
    df = pd.read_excel(filename)
    df = df.dropna(subset=['English', 'Persian', 'Pronunciation'], how='any')
    flashcards = df.to_dict(orient="records")
    return flashcards

def flip_flashcard():
    global current_flashcard
    if side.get() == 'persian':
        label_card.config(text=current_flashcard['English'])
        label_pronunciation.config(text="")
        side.set('english')
    else:
        label_card.config(text=current_flashcard['Persian'])
        if show_pronunciation.get():  # Only show pronunciation when Persian side is shown
            label_pronunciation.config(text=f"Pronunciation: {current_flashcard['Pronunciation']}")
        else:
            label_pronunciation.config(text="")
        side.set('persian')

def next_flashcard():
    global current_flashcard
    current_flashcard = random.choice(flashcards)
    
    if current_mode.get() == 'persian_to_english':
        label_card.config(text=current_flashcard['Persian'])
        label_pronunciation.config(text="")  # Hide pronunciation initially
        side.set('persian')
    else:
        label_card.config(text=current_flashcard['English'])
        label_pronunciation.config(text="")
        side.set('english')

# toggle pronunciation visibility (only when Persian side is shown)
def toggle_pronunciation():
    if side.get() == 'persian' and show_pronunciation.get():  # show on Persian side only
        label_pronunciation.config(text=f"Pronunciation: {current_flashcard['Pronunciation']}")
    else:
        label_pronunciation.config(text="")

def toggle_mode():
    if current_mode.get() == 'persian_to_english':
        current_mode.set('english_to_persian')
        next_flashcard()
    else:
        current_mode.set('persian_to_english')
        next_flashcard()

# set up the tkinter window
root = tk.Tk()
root.title("Flashcards")

# load flashcards from Excel
filename = './data.xlsx'
flashcards = load_flashcards(filename)

# side of the flashcard
side = tk.StringVar()
side.set('english')

# showing pronunciation
show_pronunciation = tk.BooleanVar()

# flashcard mode (Persian to English or English to Persian)
current_mode = tk.StringVar()
current_mode.set('persian_to_english')  # start with Persian to English mode

# create the UI components
label_card = tk.Label(root, font=("Tahoma", 24), width=30, height=5, relief="solid", anchor="center")
label_card.grid(row=0, column=0, columnspan=2, pady=10)

label_pronunciation = tk.Label(root, font=("Tahoma", 14), width=30, anchor="center")
label_pronunciation.grid(row=1, column=0, columnspan=2, pady=10)

btn_flip = tk.Button(root, text="Flip", width=20, command=flip_flashcard)
btn_flip.grid(row=2, column=0, pady=10)

btn_next = tk.Button(root, text="Next", width=20, command=next_flashcard)
btn_next.grid(row=2, column=1, pady=10)

chk_pronunciation = tk.Checkbutton(root, text="Show Pronunciation", variable=show_pronunciation, command=toggle_pronunciation)
chk_pronunciation.grid(row=3, column=0, columnspan=2)

btn_toggle_mode = tk.Button(root, text="Toggle Mode (Persian <-> English)", width=40, command=toggle_mode)
btn_toggle_mode.grid(row=4, column=0, columnspan=2, pady=10)

# start with the first flashcard
next_flashcard()

# run the tkinter loop
root.mainloop()
