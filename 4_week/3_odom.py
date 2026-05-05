import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

wheel_radius = 0.05
wheel_base = 0.2
dt = 0.1
time_steps = 300

left_wheel_speeds = np.concatenate([
    np.ones(100) * 1.0,
    np.ones(100) * 1.0,
    np.ones(100) * 0.5
])

right_wheel_speeds = np.concatenate([
    np.ones(100) * 1.0,
    np.ones(100) * 0.5,
    np.ones(100) * 1.0
])

x, y, theta = 0.0, 0.0, 0.0
positions = [(x, y)]
headings = [(x, y, theta)]

for i in range(time_steps):
    vl = left_wheel_speeds[i] * wheel_radius
    vr = right_wheel_speeds[i] * wheel_radius
    v = (vr + vl) / 2.0
    w = (vr - vl) / wheel_base
    x += v * np.cos(theta) * dt
    y += v * np.sin(theta) * dt
    theta += w * dt
    positions.append((x, y))
    headings.append((x, y, theta))

positions = np.array(positions)
headings = np.array(headings)

fig, ax = plt.subplots()
ax.set_xlim(-1, 5)
ax.set_ylim(-2, 2)
ax.set_aspect('equal')
line, = ax.plot([], [], 'b-')
dot, = ax.plot([], [], 'ro')
heading_line, = ax.plot([], [], 'g-')

def init():
    line.set_data([], [])
    dot.set_data([], [])
    heading_line.set_data([], [])
    return line, dot, heading_line

def update(frame):
    x, y, theta = headings[frame]
    line.set_data(positions[:frame, 0], positions[:frame, 1])
    dot.set_data([x], [y])
    heading_x = [x, x + 0.2 * np.cos(theta)]
    heading_y = [y, y + 0.2 * np.sin(theta)]
    heading_line.set_data(heading_x, heading_y)
    return line, dot, heading_line

ani = FuncAnimation(fig, update, frames=len(positions), init_func=init, blit=True, interval=30)
plt.show()
