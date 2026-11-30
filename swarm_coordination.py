import numpy as np
from scipy.spatial import cKDTree
import matplotlib.pyplot as plt
import matplotlib.animation as animation

N = 100
L = 10.0
V = 0.1
R = 1.0
noise = 0.2

wake_up_frame = 150
rebel_fraction = 0.20
spin_rate = 0.2

runs = 200
animation_enabled = False

rebel_mix = {
    "sync_spin": 0.0,
    "random_spin": 1.0,
    "straight": 0.0,
}

probs = np.array(list(rebel_mix.values()), dtype=float)
probs = probs / np.sum(probs)
archetype_names = list(rebel_mix.keys())
num_rebels = int(N * rebel_fraction)
max_post_wake = 400 - wake_up_frame

results = []
pos_history = []
alignment_history = []
angles_history = []
last_is_rebel = None

for run_idx in range(runs):
    pos = np.random.rand(N, 2) * L
    angles = np.random.uniform(-np.pi, np.pi, N)

    rebel_indices = (
        np.random.choice(N, size=num_rebels, replace=False)
        if num_rebels > 0
        else np.array([], dtype=int)
    )
    agent_archetypes = np.full(N, "normal", dtype="U12")
    if num_rebels > 0:
        agent_archetypes[rebel_indices] = np.random.choice(
            archetype_names, size=num_rebels, p=probs
        )

    is_rebel = np.zeros(N, dtype=bool)
    is_rebel[rebel_indices] = True

    random_spin_rates = np.random.uniform(-0.4, 0.4, N)
    woke_up = np.zeros(N, dtype=bool)
    straight_angles = np.zeros(N)

    if animation_enabled:
        pos_history = []
        alignment_history = []
        angles_history = []
        last_is_rebel = is_rebel.copy()

    survived = max_post_wake

    for frame in range(400):
        tree = cKDTree(pos, boxsize=L)
        neighbors_list = tree.query_ball_point(pos, r=R)
        new_angles = np.copy(angles)
        sin_a = np.sin(angles)
        cos_a = np.cos(angles)

        if frame == wake_up_frame:
            straight_mask = is_rebel & (agent_archetypes == "straight")
            straight_angles[straight_mask] = np.random.uniform(
                -np.pi, np.pi, size=np.sum(straight_mask)
            )
            woke_up[straight_mask] = True

        for i in range(N):
            if frame >= wake_up_frame and is_rebel[i]:
                archetype = agent_archetypes[i]
                if archetype == "sync_spin":
                    new_angles[i] = angles[i] + spin_rate
                elif archetype == "random_spin":
                    new_angles[i] = angles[i] + random_spin_rates[i]
                elif archetype == "straight":
                    new_angles[i] = straight_angles[i]
            else:
                idx = neighbors_list[i]
                avg_angle = np.arctan2(np.mean(sin_a[idx]), np.mean(cos_a[idx]))
                new_angles[i] = avg_angle + np.random.uniform(-noise, noise)

        angles = new_angles
        pos[:, 0] = (pos[:, 0] + V * np.cos(angles)) % L
        pos[:, 1] = (pos[:, 1] + V * np.sin(angles)) % L
        alignment = np.sqrt(np.mean(np.cos(angles)) ** 2 + np.mean(np.sin(angles)) ** 2)

        if animation_enabled:
            pos_history.append(pos.copy())
            angles_history.append(angles.copy())
            alignment_history.append(alignment)

        if frame >= wake_up_frame and alignment < 0.30:
            survived = frame - wake_up_frame
            break

    results.append(survived)

mean_survived = np.mean(results)
std_survived = np.std(results)
collapsed_runs = [r for r in results if r < max_post_wake]
collapse_rate = len(collapsed_runs) / runs

print(f"Runs: {runs} | Rebel Fraction: {rebel_fraction:.2f}")
print(f"Collapse Rate: {collapse_rate * 100:.1f}% ({len(collapsed_runs)}/{runs})")
print(f"Avg Frames Survived (max {max_post_wake}): {mean_survived:.2f} +/- {std_survived:.2f}")

if collapsed_runs:
    mean_collapse_speed = np.mean([1.0 / r for r in collapsed_runs if r > 0])
    print(f"Avg Time to Collapse (collapsed runs): {np.mean(collapsed_runs):.2f} +/- {np.std(collapsed_runs):.2f}")
    print(f"Avg Collapse Speed (1/duration): {mean_collapse_speed:.4f} frames^-1")

if animation_enabled and len(pos_history) > 0:
    fig, ax = plt.subplots(figsize=(6, 6))
    ax.set_xlim(0, L)
    ax.set_ylim(0, L)
    ax.set_aspect("equal")

    scat = ax.scatter(
        pos_history[0][:, 0],
        pos_history[0][:, 1],
        c=last_is_rebel,
        cmap="coolwarm",
        s=35,
    )
    quiv = ax.quiver(
        pos_history[0][:, 0],
        pos_history[0][:, 1],
        np.cos(angles_history[0]),
        np.sin(angles_history[0]),
        angles="xy",
        scale_units="xy",
        scale=2.5,
    )
    title_text = ax.set_title("")

    def update(frame_idx):
        scat.set_offsets(pos_history[frame_idx])
        quiv.set_UVC(np.cos(angles_history[frame_idx]), np.sin(angles_history[frame_idx]))
        quiv.set_offsets(pos_history[frame_idx])
        status = "Rebellion Active" if frame_idx >= wake_up_frame else "Pre-Wake"
        title_text.set_text(
            f"Frame {frame_idx} | {status} | Alignment: {alignment_history[frame_idx]:.3f}"
        )
        return scat, quiv, title_text

    ani = animation.FuncAnimation(
        fig, update, frames=len(pos_history), interval=30, blit=False, repeat=False
    )
    plt.show()