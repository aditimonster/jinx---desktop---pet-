import tkinter as tk
from PIL import Image, ImageTk
import random

# --- Config ---
IMAGE_PATH = "jinx_transparent.png"  # Same folder mein rakhna
PET_SIZE = 120  # pixels
SPEED = 3
BOUNCE_MESSAGES = ["pow pow! 💥", "Jinx was here! 🔵", "BOOM! 💜", "hehe~ 😈", "don't touch me!"]

class JinxPet:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Jinx")
        self.root.overrideredirect(True)          # No title bar
        self.root.wm_attributes("-topmost", True) # Always on top
        self.root.wm_attributes("-transparentcolor", "black")  # Transparent bg
        self.root.config(bg="black")

        # Screen size
        self.sw = self.root.winfo_screenwidth()
        self.sh = self.root.winfo_screenheight()

        # Load image
        img = Image.open(IMAGE_PATH).convert("RGBA")
        img = img.resize((PET_SIZE, PET_SIZE), Image.LANCZOS)
        self.photo = ImageTk.PhotoImage(img)

        self.label = tk.Label(self.root, image=self.photo, bg="black", cursor="hand2")
        self.label.pack()

        # Starting position
        self.x = random.randint(0, self.sw - PET_SIZE)
        self.y = random.randint(0, self.sh - PET_SIZE - 50)
        self.dx = SPEED * random.choice([-1, 1])
        self.dy = SPEED * random.choice([-1, 1])

        self.root.geometry(f"{PET_SIZE}x{PET_SIZE}+{self.x}+{self.y}")

        # Click to show message
        self.label.bind("<Button-1>", self.on_click)

        # Drag support
        self.label.bind("<ButtonPress-1>", self.start_drag)
        self.label.bind("<B1-Motion>", self.do_drag)

        self.dragging = False
        self.move()
        self.root.mainloop()

    def move(self):
        if not self.dragging:
            self.x += self.dx
            self.y += self.dy

            # Bounce off edges
            if self.x <= 0 or self.x >= self.sw - PET_SIZE:
                self.dx *= -1
            if self.y <= 0 or self.y >= self.sh - PET_SIZE - 50:
                self.dy *= -1

            self.x = max(0, min(self.x, self.sw - PET_SIZE))
            self.y = max(0, min(self.y, self.sh - PET_SIZE - 50))

            self.root.geometry(f"+{self.x}+{self.y}")

        self.root.after(30, self.move)

    def on_click(self, event):
        msg = random.choice(BOUNCE_MESSAGES)
        popup = tk.Toplevel(self.root)
        popup.overrideredirect(True)
        popup.wm_attributes("-topmost", True)
        popup.config(bg="#1a0033")
        tk.Label(popup, text=msg, fg="#00cfff", bg="#1a0033",
                 font=("Arial", 11, "bold"), padx=8, pady=4).pack()
        popup.geometry(f"+{self.x}+{self.y - 40}")
        popup.after(1500, popup.destroy)

    def start_drag(self, event):
        self.dragging = True
        self._drag_x = event.x
        self._drag_y = event.y

    def do_drag(self, event):
        self.x = self.root.winfo_x() + event.x - self._drag_x
        self.y = self.root.winfo_y() + event.y - self._drag_y
        self.root.geometry(f"+{self.x}+{self.y}")
        self.dragging = False  # Resume movement after drag

JinxPet()
