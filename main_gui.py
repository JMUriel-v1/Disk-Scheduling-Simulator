"""
MEMBER 4: GUI and integration (ttk)
Flow:  Start screen (choose algorithm from a drop-down) -> Input screen
       -> Run -> Result window.
Contains no algorithm logic. It only collects input, calls the other
files, and displays results.
Run:  python main_gui.py
"""

import tkinter as tk
from tkinter import ttk

from input_validator import validate
from fcfs_sstf import fcfs, sstf
from scan_compare import scan

# ---------- colors (change these to re-theme the whole app) ----------
BG = "#16213a"        # window background (deep navy)
CARD = "#22305a"      # centered panel
ACCENT = "#4fc3f7"    # titles, highlights
ACCENT_DARK = "#2a9fd6"
TEXT = "#f2f6fc"
MUTED = "#a9b8d6"
FIELD = "#ffffff"
FIELD_TEXT = "#16213a"
ERROR = "#ff8a80"

PLACEHOLDER = "Select an algorithm"

ALGORITHMS = {
    "FCFS": "FCFS: First Come, First Served\n"
            "Serves the requests in the exact order they arrive.",
    "SSTF": "SSTF: Shortest Seek Time First\n"
            "Always serves the request closest to the current head position.",
    "SCAN": "SCAN (Elevator)\n"
            "Moves in one direction until the disk end, then reverses\n"
            "and serves the remaining requests.",
}


def setup_styles(root):
    style = ttk.Style(root)
    style.theme_use("clam")

    root.configure(bg=BG)
    # colors for the drop-down list of the combobox
    root.option_add("*TCombobox*Listbox.background", FIELD)
    root.option_add("*TCombobox*Listbox.foreground", FIELD_TEXT)
    root.option_add("*TCombobox*Listbox.selectBackground", ACCENT)
    root.option_add("*TCombobox*Listbox.selectForeground", FIELD_TEXT)
    root.option_add("*TCombobox*Listbox.font", ("Segoe UI", 11))

    style.configure("BG.TFrame", background=BG)
    style.configure("Card.TFrame", background=CARD)
    style.configure("Card.TLabel", background=CARD, foreground=TEXT, font=("Segoe UI", 11))
    style.configure("Title.TLabel", background=CARD, foreground=ACCENT, font=("Segoe UI", 20, "bold"))
    style.configure("Sub.TLabel", background=CARD, foreground=MUTED, font=("Segoe UI", 10))
    style.configure("Error.TLabel", background=CARD, foreground=ERROR, font=("Segoe UI", 10))
    style.configure("Total.TLabel", background=CARD, foreground=ACCENT, font=("Segoe UI", 13, "bold"))

    style.configure("TEntry", fieldbackground=FIELD, foreground=FIELD_TEXT, padding=5)
    style.configure("TCombobox", fieldbackground=FIELD, background=FIELD,
                    foreground=FIELD_TEXT, arrowcolor=FIELD_TEXT, padding=5)
    style.map("TCombobox",
              fieldbackground=[("readonly", FIELD)],
              foreground=[("readonly", FIELD_TEXT)],
              selectbackground=[("readonly", FIELD)],
              selectforeground=[("readonly", FIELD_TEXT)])

    style.configure("Main.TButton", background=ACCENT, foreground=FIELD_TEXT,
                    font=("Segoe UI", 11, "bold"), padding=(18, 8), borderwidth=0)
    style.map("Main.TButton",
              background=[("disabled", "#4a5a80"), ("active", ACCENT_DARK)],
              foreground=[("disabled", "#8e9bbb")])
    style.configure("Ghost.TButton", background=CARD, foreground=TEXT,
                    font=("Segoe UI", 10), padding=(14, 8), borderwidth=1)
    style.map("Ghost.TButton", background=[("active", "#2d3d6e")])

    style.configure("Treeview", background=FIELD, fieldbackground=FIELD,
                    foreground=FIELD_TEXT, rowheight=26, font=("Segoe UI", 10))
    style.configure("Treeview.Heading", background=ACCENT, foreground=FIELD_TEXT,
                    font=("Segoe UI", 10, "bold"), padding=5)
    style.map("Treeview.Heading", background=[("active", ACCENT_DARK)])


class DiskSchedulingApp:
    def __init__(self, root):
        self.root = root
        root.title("Disk Scheduling Simulator")
        root.geometry("580x470")
        root.minsize(580, 470)
        setup_styles(root)

        self.algorithm = None
        self.result_window = None

        self.container = ttk.Frame(root, style="BG.TFrame")
        self.container.pack(fill="both", expand=True)

        self.show_start_screen()

    # ---------- helpers ----------
    def new_card(self):
        """Clear the screen and return a new panel centered in the window."""
        for widget in self.container.winfo_children():
            widget.destroy()
        card = ttk.Frame(self.container, style="Card.TFrame", padding=(40, 30))
        card.place(relx=0.5, rely=0.5, anchor="center")
        return card

    # ---------- screen 1: choose algorithm ----------
    def show_start_screen(self):
        card = self.new_card()

        ttk.Label(card, text="Disk Scheduling Simulator", style="Title.TLabel").pack()
        ttk.Label(card, text="Choose an algorithm to begin", style="Sub.TLabel").pack(pady=(4, 22))

        self.algo_var = tk.StringVar(value=PLACEHOLDER)
        algo_box = ttk.Combobox(card, textvariable=self.algo_var, values=list(ALGORITHMS),
                                state="readonly", width=26, justify="center",
                                font=("Segoe UI", 12))
        algo_box.pack()
        algo_box.bind("<<ComboboxSelected>>", self.on_algorithm_selected)

        # description sits right below the drop-down, centered, fixed height so nothing jumps
        self.desc_label = tk.Label(card, text="Pick one from the list to see how it works.",
                                   bg=CARD, fg=MUTED, font=("Segoe UI", 10),
                                   justify="center", height=4, width=46, wraplength=380)
        self.desc_label.pack(pady=(16, 10))

        self.continue_btn = ttk.Button(card, text="Continue", style="Main.TButton",
                                       command=self.go_to_input, state="disabled")
        self.continue_btn.pack()

    def on_algorithm_selected(self, event=None):
        name = self.algo_var.get()
        if name in ALGORITHMS:
            self.desc_label.config(text=ALGORITHMS[name], fg=TEXT)
            self.continue_btn.config(state="normal")

    def go_to_input(self):
        name = self.algo_var.get()
        if name in ALGORITHMS:
            self.show_input_screen(name)

    # ---------- screen 2: input ----------
    def show_input_screen(self, algorithm):
        self.algorithm = algorithm
        card = self.new_card()

        self.head_var = tk.StringVar(value="53")
        self.queue_var = tk.StringVar(value="98, 183, 37, 122, 14, 124, 65, 67")
        self.min_var = tk.StringVar(value="0")
        self.max_var = tk.StringVar(value="199")
        self.dir_var = tk.StringVar(value="up")

        ttk.Label(card, text=algorithm, style="Title.TLabel").pack()
        ttk.Label(card, text="Enter the values below", style="Sub.TLabel").pack(pady=(4, 16))

        form = ttk.Frame(card, style="Card.TFrame")
        form.pack()

        rows = [
            ("Initial head position", self.head_var),
            ("Request queue (comma separated)", self.queue_var),
            ("Disk minimum cylinder", self.min_var),
            ("Disk maximum cylinder", self.max_var),
        ]
        for i, (label, var) in enumerate(rows):
            ttk.Label(form, text=label, style="Card.TLabel").grid(row=i, column=0, sticky="w",
                                                                  pady=6, padx=(0, 16))
            ttk.Entry(form, textvariable=var, width=30).grid(row=i, column=1, pady=6)

        if algorithm == "SCAN":
            ttk.Label(form, text="Initial direction", style="Card.TLabel").grid(
                row=len(rows), column=0, sticky="w", pady=6, padx=(0, 16))
            ttk.Combobox(form, textvariable=self.dir_var, values=("up", "down"),
                         state="readonly", width=28).grid(row=len(rows), column=1, pady=6)

        self.error_label = ttk.Label(card, text="", style="Error.TLabel",
                                     wraplength=420, justify="center")
        self.error_label.pack(pady=(10, 4))

        buttons = ttk.Frame(card, style="Card.TFrame")
        buttons.pack(fill="x", pady=(8, 0))
        ttk.Button(buttons, text="Back", style="Ghost.TButton",
                   command=self.show_start_screen).pack(side="left")
        ttk.Button(buttons, text="Run", style="Main.TButton", command=self.run).pack(side="right")

    # ---------- run ----------
    def run(self):
        data, error = validate(self.head_var.get(), self.queue_var.get(),
                               self.min_var.get(), self.max_var.get(), self.dir_var.get())
        if error:
            self.error_label.config(text="Error: " + error)
            return
        self.error_label.config(text="")

        if self.algorithm == "FCFS":
            result = fcfs(data["head"], data["queue"])
        elif self.algorithm == "SSTF":
            result = sstf(data["head"], data["queue"])
        else:
            result = scan(data["head"], data["queue"], data["min"], data["max"], data["direction"])

        self.show_result_window(result, data)

    # ---------- result window ----------
    def show_result_window(self, result, data):
        if self.result_window is not None and self.result_window.winfo_exists():
            self.result_window.destroy()

        win = tk.Toplevel(self.root)
        self.result_window = win
        win.title(f"Result: {result['algorithm']}")
        win.configure(bg=BG)
        win.geometry("700x620")
        win.minsize(700, 620)
        win.transient(self.root)
        win.grab_set()  # user closes this window (X) to return to the input screen

        card = ttk.Frame(win, style="Card.TFrame", padding=(25, 20))
        card.place(relx=0.5, rely=0.5, anchor="center", relwidth=0.93, relheight=0.93)

        ttk.Label(card, text=f"{result['algorithm']} Result", style="Title.TLabel").pack()

        info = (
            f"Initial head: {result['initial_head']}\n"
            f"Request queue: {', '.join(map(str, data['queue']))}\n"
            f"Service sequence: {', '.join(map(str, result['sequence']))}"
        )
        if self.algorithm == "SCAN":
            info += f"\nFull path (includes disk end): {' -> '.join(map(str, result['path']))}"
        ttk.Label(card, text=info, style="Card.TLabel", justify="center",
                  wraplength=600).pack(pady=12)

        table_frame = ttk.Frame(card, style="Card.TFrame")
        table_frame.pack(fill="both", expand=True)
        table = ttk.Treeview(table_frame, columns=("step", "from", "to", "move"),
                             show="headings", height=8)
        for col, title in (("step", "Step"), ("from", "From"), ("to", "To"), ("move", "Movement")):
            table.heading(col, text=title)
            table.column(col, width=100, anchor="center")
        scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview)
        table.configure(yscrollcommand=scrollbar.set)
        table.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        current = result["initial_head"]
        for i, (pos, move) in enumerate(zip(result["path"], result["movements"]), start=1):
            table.insert("", "end", values=(i, current, pos, move))
            current = pos

        ttk.Label(card, text=f"Total head movement: {result['total']} cylinders",
                  style="Total.TLabel").pack(pady=12)

        ttk.Button(card, text="Choose another algorithm", style="Main.TButton",
                   command=lambda: self.back_to_start(win)).pack()

    def back_to_start(self, win):
        win.destroy()
        self.show_start_screen()


if __name__ == "__main__":
    root = tk.Tk()
    DiskSchedulingApp(root)
    root.mainloop()
