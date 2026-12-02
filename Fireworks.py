import tkinter as tk
import random
import math

WIDTH, HEIGHT = 700, 500
COLORS = ["#ff4d4d", "#ffd11a", "#33ccff", "#66ff66", "#ff66cc", "#ffffff"]
AUTO_LAUNCH_MS = 900

root = tk.Tk()
root.title("Fireworks")
canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="#0b0d17")
canvas.pack()

MAX_PARTICLES = 150
particles = []

def explode(x, y):
    if len(particles) > MAX_PARTICLES:
        return
    color = random.choice(COLORS)
    for _ in range(35):
        angle = random.uniform(0, 2 * math.pi)
        speed = random.uniform(2, 7)
        dot = canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill=color, outline="")
        particles.append({
            "id": dot,
            "type": "spark",
            "vx": math.cos(angle) * speed,
            "vy": abs(math.sin(angle)) * speed + 1.2,
            "life": random.randint(25, 45)
        })

def launch_rocket(x=None):
    if len(particles) > MAX_PARTICLES:
        return
    if x is None:
        x = random.randint(60, WIDTH - 60)
    y = HEIGHT - 5
    dot = canvas.create_oval(x - 3, y - 3, x + 3, y + 3, fill="#ffffff", outline="")
    particles.append({
        "id": dot,
        "type": "rocket",
        "vx": random.uniform(-1, 1),
        "vy": random.uniform(-14, -10),
        "life": 100
    })

def on_click(event):
    launch_rocket(event.x)

def auto_launch():
    launch_rocket()
    root.after(AUTO_LAUNCH_MS, auto_launch)

GRAVITY = 0.25

def update():
    alive = []
    for p in particles:
        p["vy"] += GRAVITY
        canvas.move(p["id"], p["vx"], p["vy"])

        if p["type"] == "rocket":
            if p["vy"] >= 0:
                x1, y1, x2, y2 = canvas.coords(p["id"])
                canvas.delete(p["id"])
                explode((x1 + x2) / 2, (y1 + y2) / 2)
            else:
                alive.append(p)
        else:
            p["life"] -= 1
            if p["life"] > 0:
                alive.append(p)
            else:
                canvas.delete(p["id"])

    particles[:] = alive
    root.after(33, update)

canvas.bind("<Button-1>", on_click)
auto_launch()
update()
root.mainloop()