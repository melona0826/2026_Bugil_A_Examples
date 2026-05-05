import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

x_data, y_data = [], []
fig, ax = plt.subplots()
line, = ax.plot([], [], lw=2)
ax.set_xlim(0, 2*np.pi)
ax.set_ylim(-1.1, 1.1)

def update(frame):
    x_data.append(frame)
    y_data.append(np.sin(frame))
    line.set_data(x_data, y_data)

    # 마지막 프레임 처리로 잔상 제거
    if frame == frames[-1]:
        x_data.clear()
        y_data.clear()
    return line,

frames = np.linspace(0, 2*np.pi, 300)
ani = FuncAnimation(fig, update, frames=frames, blit=True, interval=10)

plt.show()
