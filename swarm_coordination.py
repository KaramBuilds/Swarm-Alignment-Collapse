import numpy as np
from scipy.spatial import cKDTree

N = 100
L = 10.0
V = 0.1
R = 1.0
noise = 0.2

pos = np.random.rand(N, 2) * L

angles = np.random.uniform(-np.pi, np.pi, N)

wake_up_frame = 150
rebel_fraction = 0.90
spin_rate = 0.2

is_rebel = np.zeros(N, dtype=bool)
is_rebel[:int(N * rebel_fraction)] = True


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
    if frame >= wake_up_frame and alignment < 0.30:
        print(f"Collapsed at frame {frame} -> Duration = {frame- wake_up_frame}")
        break
    if frame % 10 == 0:
        print(f"Frame {frame}: Alignment = {alignment:.3f}")