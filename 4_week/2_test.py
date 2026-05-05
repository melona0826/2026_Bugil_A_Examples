import numpy as np
import matplotlib.pyplot as plt

from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots(figsize=(10,6))
ax.grid()

x, y = [], []
line, = plt.plot([], [], )

def init():
    ax.set_xlim(0, 4*np.pi)
    ax.set_ylim(-1.2, 1.2)

    # X축 단위 표시를 pi 단위로 표시
    ax.set_xticks([0,np.pi,2* np.pi,3*np.pi,4*np.pi])

    return line,

def update(i):
    x.append(i)
    y = np.sin(x)

    line.set_data(x, y)

    return line,

ani = FuncAnimation(fig=fig, func=update, frames=np.linspace(0, 4*np.pi, 200),
                    init_func=init, interval=20, blit=False)

plt.show()
