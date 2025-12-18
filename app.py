import tkinter as tk

# ---------------- THEME ---------------- #
THEME = {
    "bg": "#0f172a",          # page background (slate-900)
    "card": "#111827",        # board card background (gray-900)
    "grid_line": "#243244",   # subtle grid lines
    "cell": "#0b1220",        # cell background
    "cell_hover": "#14213a",  # hover background
    "text": "#e5e7eb",        # primary text
    "muted": "#9ca3af",       # secondary text
    "accent": "#60a5fa",      # accent blue
    "win": "#34d399",         # win green
    "danger": "#fb7185",      # reset / emphasis
}

CELL_FONT = ("Segoe UI", 30, "bold")
UI_FONT = ("Segoe UI", 12)
TITLE_FONT = ("Segoe UI", 20, "bold")


# ---------------- GAME STATE ---------------- #
players = {"X": "Player X", "O": "Player O"}
current_player = "X"
game_over = False


# ---------------- LOGIC ---------------- #
def start_game():
    global players, current_player, game_over

    x = entry_x.get().strip()
    o = entry_o.get().strip()

    players = {
        "X": x if x else "Player X",
        "O": o if o else "Player O",
    }

    current_player = "X"
    game_over = False

    setup_frame.pack_forget()
    game_frame.pack(padx=18, pady=18)

    hide_overlay()
    reset_board()
    update_status()


def update_status():
    status_label.config(
        text=f"{players[current_player]} ({current_player}) • Your move",
        fg=THEME["text"]
    )


def set_cells_enabled(enabled: bool):
    state = "normal" if enabled else "disabled"
    for b in buttons:
        b.config(state=state)


def check_game_end():
    global game_over

    wins = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in wins:
        t = buttons[a]["text"]
        if t != "" and t == buttons[b]["text"] == buttons[c]["text"]:
            game_over = True
            for i in (a, b, c):
                buttons[i].config(bg="#0b2a20", fg=THEME["win"])
            set_cells_enabled(False)
            show_overlay(f"{players[current_player]} wins!")
            return

    if all(btn["text"] != "" for btn in buttons):
        game_over = True
        set_cells_enabled(False)
        show_overlay("Draw!")


def play(i: int):
    global current_player
    if game_over:
        return
    if buttons[i]["text"] != "":
        return

    buttons[i].config(text=current_player, fg=THEME["text"])
    check_game_end()
    if not game_over:
        current_player = "O" if current_player == "X" else "X"
        update_status()


def reset_board():
    global current_player, game_over
    current_player = "X"
    game_over = False
    for b in buttons:
        b.config(
            text="",
            bg=THEME["cell"],
            fg=THEME["text"],
            state="normal"
        )


def reset_game():
    hide_overlay()
    reset_board()
    update_status()


# ---------------- UI: OVERLAY ---------------- #
def show_overlay(message: str):
    overlay_label.config(text=message)
    overlay.place(relx=0.5, rely=0.5, anchor="center")


def hide_overlay():
    overlay.place_forget()


# ---------------- UI: HOVER STATES ---------------- #
def on_cell_enter(i: int):
    if not game_over and buttons[i]["text"] == "":
        buttons[i].config(bg=THEME["cell_hover"])


def on_cell_leave(i: int):
    if buttons[i]["text"] == "":
        buttons[i].config(bg=THEME["cell"])


# ---------------- APP ---------------- #
root = tk.Tk()
root.title("Tic Tac Toe")
root.configure(bg=THEME["bg"])
root.resizable(False, False)

# -------- SETUP SCREEN -------- #
setup_frame = tk.Frame(root, bg=THEME["bg"])
setup_frame.pack(padx=18, pady=18)

tk.Label(
    setup_frame,
    text="Tic Tac Toe",
    font=TITLE_FONT,
    bg=THEME["bg"],
    fg=THEME["text"]
).pack(pady=(6, 14))

tk.Label(
    setup_frame,
    text="Enter player names (optional)",
    font=UI_FONT,
    bg=THEME["bg"],
    fg=THEME["muted"]
).pack(pady=(0, 14))

form = tk.Frame(setup_frame, bg=THEME["bg"])
form.pack(fill="x")

tk.Label(form, text="Player X", font=UI_FONT, bg=THEME["bg"], fg=THEME["muted"]).grid(row=0, column=0, sticky="w", pady=(0, 6))
entry_x = tk.Entry(form, font=UI_FONT, width=26, relief="flat")
entry_x.grid(row=1, column=0, pady=(0, 14))
entry_x.insert(0, "Player X")

tk.Label(form, text="Player O", font=UI_FONT, bg=THEME["bg"], fg=THEME["muted"]).grid(row=2, column=0, sticky="w", pady=(0, 6))
entry_o = tk.Entry(form, font=UI_FONT, width=26, relief="flat")
entry_o.grid(row=3, column=0, pady=(0, 16))
entry_o.insert(0, "Player O")

start_btn = tk.Button(
    setup_frame,
    text="Start Game",
    font=("Segoe UI", 12, "bold"),
    bg=THEME["accent"],
    fg="#0b1220",
    activebackground=THEME["accent"],
    activeforeground="#0b1220",
    relief="flat",
    cursor="hand2",
    command=start_game
)
start_btn.pack(fill="x", ipady=8)

# -------- GAME SCREEN -------- #
game_frame = tk.Frame(root, bg=THEME["bg"])

status_label = tk.Label(
    game_frame,
    text="",
    font=("Segoe UI", 12, "bold"),
    bg=THEME["bg"],
    fg=THEME["text"]
)
status_label.pack(pady=(0, 10))

# Board card
card = tk.Frame(game_frame, bg=THEME["card"], bd=0, highlightthickness=0)
card.pack()

grid = tk.Frame(card, bg=THEME["grid_line"], padx=2, pady=2)
grid.pack(padx=10, pady=10)

buttons = []
for i in range(9):
    b = tk.Button(
        grid,
        text="",
        font=CELL_FONT,
        width=3,
        height=1,
        bg=THEME["cell"],
        fg=THEME["text"],
        activebackground=THEME["cell_hover"],
        activeforeground=THEME["text"],
        relief="flat",
        cursor="hand2",
        command=lambda i=i: play(i)
    )
    r, c = divmod(i, 3)
    b.grid(row=r, column=c, padx=2, pady=2, sticky="nsew")
    b.bind("<Enter>", lambda e, i=i: on_cell_enter(i))
    b.bind("<Leave>", lambda e, i=i: on_cell_leave(i))
    buttons.append(b)

# Overlay centered in the board (message + reset)
overlay = tk.Frame(card, bg=THEME["card"], bd=0, highlightthickness=0)
overlay_label = tk.Label(
    overlay,
    text="",
    font=("Segoe UI", 18, "bold"),
    bg=THEME["card"],
    fg=THEME["text"]
)
overlay_label.pack(padx=18, pady=(10, 10))

reset_btn = tk.Button(
    overlay,
    text="Reset",
    font=("Segoe UI", 11, "bold"),
    bg=THEME["danger"],
    fg="#0b1220",
    activebackground=THEME["danger"],
    activeforeground="#0b1220",
    relief="flat",
    cursor="hand2",
    command=reset_game
)
reset_btn.pack(pady=(0, 12), ipadx=18, ipady=6)

# Start on setup screen
root.mainloop()
