import tkinter as tk
import random
import math

WIDTH, HEIGHT = 700, 450
PARTICLE_COUNT = 80

window = tk.Tk()
window.title("Interactive Particle Field")
window.geometry(f"{WIDTH}x{HEIGHT}")
window.configure(bg="black")
window.resizable(False, False)

canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg="black", highlightthickness=0)
canvas.pack()

mouse_x, mouse_y = WIDTH // 2, HEIGHT // 2

particles = []

for _ in range(PARTICLE_COUNT):
    x = random.randint(0, WIDTH)
    y = random.randint(0, HEIGHT)
    r = random.randint(3, 6)

    p = {
        "x": x,
        "y": y,
        "dx": random.uniform(-1.5, 1.5),
        "dy": random.uniform(-1.5, 1.5),
        "r": r,
        "id": canvas.create_oval(
            x-r, y-r, x+r, y+r,
            fill=random.choice(["#38bdf8", "#a855f7", "#22c55e", "#f472b6"]),
            outline=""
        )
    }
    particles.append(p)

def move_particles():
    for p in particles:
        dx = mouse_x - p["x"]
        dy = mouse_y - p["y"]
        dist = math.hypot(dx, dy) + 0.1

        force = min(80 / dist, 2)

        p["x"] -= (dx / dist) * force
        p["y"] -= (dy / dist) * force

        p["x"] += p["dx"]
        p["y"] += p["dy"]

        if p["x"] < 0 or p["x"] > WIDTH:
            p["dx"] *= -1
        if p["y"] < 0 or p["y"] > HEIGHT:
            p["dy"] *= -1

        canvas.coords(
            p["id"],
            p["x"]-p["r"], p["y"]-p["r"],
            p["x"]+p["r"], p["y"]+p["r"]
        )

    window.after(16, move_particles)

def track_mouse(event):
    global mouse_x, mouse_y
    mouse_x, mouse_y = event.x, event.y

canvas.bind("<Motion>", track_mouse)

move_particles()
window.mainloop()
