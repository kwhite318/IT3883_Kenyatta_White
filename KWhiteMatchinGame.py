import time
from tkinter import *
from tkinter import messagebox
from random import randint


class ButtonWrapper:
    def __init__(self, id="", row=-1, col=-1, c=""):
        self.ID = id
        self.ROW = row
        self.COL = col
        self.COLOR = c
        self.MATCHED = False  # new - keeps track of tiles that are already removed
        self.BUTTON_OBJ = None


# will checks if two tiles are flipped and if they match

def check_match():
    global buttons
    clicked = []
    for b in buttons.values():
        if b.BUTTON_OBJ['relief'] == "sunken":
            clicked.append(b)
    if len(clicked) >= 2:
        # comparing the saved color instead of what the button is showing
        if clicked[0].COLOR == clicked[1].COLOR:
            # its a match so turn them black and disable them so they cant be clicked again
            for t in (clicked[0], clicked[1]):
                t.MATCHED = True
                t.BUTTON_OBJ.configure(fg='black', bg='black', relief='raised', state=DISABLED)
        else:
            # no match so it will flip them back over
            clicked[0].BUTTON_OBJ.configure(fg='SystemButtonFace', bg='SystemButtonFace', relief='raised')
            clicked[1].BUTTON_OBJ.configure(fg='SystemButtonFace', bg='SystemButtonFace', relief='raised')

        # if every tile is matched the game is over
        if all(b.MATCHED for b in buttons.values()):
            messagebox.showinfo("You win!", "You found all the matches!\nGo to File > New Game to play again.")


# when a tile is clicked show its color

def button_pushed(pushed_id):
    global buttons
    tile = buttons[pushed_id]

    # ignore the click if the tile is already matched
    if tile.MATCHED:
        return

    #ignore the click if this tile is already flipped, so it cant match with itself
    if tile.BUTTON_OBJ['relief'] == "sunken":
        return

    tile.BUTTON_OBJ.configure(bg=tile.COLOR, relief="sunken")
    # using after() instead of time.sleep so the second color actually shows up before checking
    tile.BUTTON_OBJ.after(1500, check_match)


def close_options(top):
    top.destroy()


# checks the rows/cols the player typed, fixes them if needed and then saves them

def save_options(row_text, col_text, top):
    global rows, cols

    #make sure they typed actual numbers
    try:
        r = int(row_text)
        c = int(col_text)
    except ValueError:
        messagebox.showerror("Invalid input", "Rows and columns have to be whole numbers.", parent=top)
        return
    if r < 1 or c < 1:
        messagebox.showerror("Invalid input", "Rows and columns have to be at least 1.", parent=top)
        return

    # this was the crash- an odd number of tiles cant be split into pairs
    # so i add one more column and let the player know
    if (r * c) % 2 == 1:
        c += 1
        messagebox.showinfo(
            "Board adjusted",
            f"A {r} x {c - 1} board has an odd number of tiles so one tile wouldnt have a match.\n"
            f"The board was changed to {r} x {c}.",
            parent=top,
        )

    rows = r
    cols = c
    top.destroy()
    reset_game()


#draws the options window

def options():
    top = Toplevel(root)
    top.geometry("250x250")

    # filling in the current size so the player can see it
    row_val = StringVar(value=str(rows))
    col_val = StringVar(value=str(cols))

    Label(top, text="Rows").pack()
    row = Entry(top, width=25, textvariable=row_val)
    row.pack()

    Label(top, text="Columns").pack()
    col = Entry(top, width=25, textvariable=col_val)
    col.pack()

    save = Button(top, text="Save", command=lambda: save_options(row_val.get(), col_val.get(), top))
    close = Button(top, text="Close", command=lambda: close_options(top))
    save.pack(pady=5, side=TOP)
    close.pack(pady=5, side=TOP)


#this resets the game- clear, shuffle and redraw the board

def reset_game():
    global buttons, cols

    # just to make sure in case rows/columns were set someone that i'm overlooking
    if (rows * cols) % 2 == 1:
        cols += 1

    for b in buttons.values():
        b.BUTTON_OBJ.destroy()

    buttons = {}

    for i in range(rows):
        for j in range(cols):
            id = (i * cols) + j
            b = ButtonWrapper(id=str(id), row=i, col=j)
            b.BUTTON_OBJ = Button(root, text="     ", command=lambda bid=b.ID: button_pushed(bid), height=3, width=7)
            buttons[b.ID] = b

    ids = list(range(rows * cols))
    while len(ids) > 0:
        a = ids[randint(0, len(ids) - 1)]
        ids.remove(a)
        b = ids[randint(0, len(ids) - 1)]
        ids.remove(b)
        color = colors[randint(0, len(colors) - 1)]
        buttons[str(a)].COLOR = color
        buttons[str(b)].COLOR = color

    for b in buttons.values():
        b.BUTTON_OBJ.configure(fg='SystemButtonFace', bg='SystemButtonFace', relief='raised')

    for b in buttons.values():
        b.BUTTON_OBJ.grid(row=b.ROW, column=b.COL)


# main

rows = 5
cols = 6

buttons = {}
root = Tk()
menubar = Menu(root)

colors = ['red', 'green', 'blue', 'cyan', 'yellow', 'magenta']

file = Menu(menubar, tearoff=0)
menubar.add_cascade(label='File', menu=file)
file.add_command(label='New Game', command=reset_game)
file.add_command(label='Options', command=options)
file.add_separator()
file.add_command(label='Exit', command=root.destroy)

reset_game()

root.grid_rowconfigure(0, minsize=40)
root.config(menu=menubar)

root.mainloop()