import numpy as np
from scipy.spatial import cKDTree
import matplotlib.pyplot as plt
import matplotlib.animation as animation

N = 100
L = 10.0
V = 0.1
R = 1.0
noise = 0.2

pos = np.random.rand(N, 2) * L

angles = np.random.uniform(-np.pi, np.pi, N)

wake_up_frame = 150
rebel_fraction = 0.10
spin_rate = 0.2

is_rebel = np.zeros(N, dtype=bool)
is_rebel[:int(N * rebel_fraction)] = True

pos_history = []
alignment_history = []
angles_history = []

for frame in range(400):
    tree = cKDTree(pos, boxsize=L)
    neighbors_list = tree.query_ball_point(pos, r=R)
    new_angles = np.copy(angles)
    sin_a = np.sin(angles)
    cos_a = np.cos(angles)
    for i in range(N):
        if frame >= wake_up_frame and is_rebel[i]:
            new_angles[i] = angles[i] + spin_rate
        else:
            idx = neighbors_list[i]
            avg_angle = np.arctan2(np.mean(sin_a[idx]), np.mean(cos_a[idx])) 
            new_angles[i] = avg_angle + np.random.uniform(-noise, noise)
    angles = new_angles
    pos[:, 0] = (pos[:, 0] + V * np.cos(angles)) % L
    pos[:, 1] = (pos[:, 1] + V * np.sin(angles)) % L
    alignment = np.sqrt(np.mean(np.cos(angles)) ** 2 + np.mean(np.sin(angles)) ** 2)
    pos_history.append(pos.copy())
    angles_history.append(angles.copy())
    alignment_history.append(alignment)
    if frame >= wake_up_frame and alignment < 0.30:
        print(f"Collapsed at frame {frame} -> Duration = {frame- wake_up_frame}")
        break
    if frame % 10 == 0:
        print(f"Frame {frame}: Alignment = {alignment:.3f}")
fig, ax = plt.subplots(figsize=(6, 6))
ax.set_xlim(0, L)
ax.set_ylim(0, L)

ax.set_aspect("equal")

scat = ax.scatter(pos_history[0][:, 0], pos_history[0][:, 1], c=is_rebel, cmap="coolwarm", s=35)

quiv = ax.quiver(pos_history[0][:, 0], pos_history[0][:, 1], np.cos(angles_history[0]), np.sin(angles_history[0]), angles="xy", scale_units="xy", scale=2.5)

title_text = ax.set_title("")

def update(frame_idx):
    scat.set_offsets(pos_history[frame_idx])
    quiv.set_UVC(np.cos(angles_history[frame_idx]), np.sin(angles_history[frame_idx]))

    quiv.set_offsets(pos_history[frame_idx])
    status = "Rebellion Active" if frame_idx >= wake_up_frame else "Pre-Wake"
    title_text.set_text(f"Frame {frame_idx} | {status} | Alignment: {alignment_history[frame_idx]:.3f}")

    return scat, quiv, title_text

ani = animation.FuncAnimation(fig, update, frames=len(pos_history), interval=30, blit=False, repeat=False)
plt.show()