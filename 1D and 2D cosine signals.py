import numpy as np
import matplotlib.pyplot as plt

# ==========================================
# PART 1: 1D Cosine Signal
# ==========================================
omega_1d = 2 * np.pi * 0.05  # Angular frequency (rad/sample)
n = np.arange(0, 128)
cos_1d = np.cos(omega_1d * n)

fig1, ax1 = plt.subplots(figsize=(8, 3.5))
ax1.plot(n, cos_1d, color="tab:blue")
ax1.set_title(f"1D Cosine Signal (omega = {omega_1d:.3f} rad/sample)")
ax1.set_xlabel("Sample Index (n)")
ax1.set_ylabel("Amplitude")
ax1.grid(True)
fig1.tight_layout()
fig1.savefig("exp3_cosine_1d.png", dpi=150)

# ==========================================
# PART 2: 2D Cosine Signals (w1, w2 in [0, pi], step pi/8)
# ==========================================
w_values = np.arange(0, np.pi + 1e-9, np.pi / 8)
x = np.arange(0, 64)
y = np.arange(0, 64)
X, Y = np.meshgrid(x, y)

fig2, axes = plt.subplots(len(w_values), len(w_values), figsize=(10, 10))
for i, w1 in enumerate(w_values):
    for j, w2 in enumerate(w_values):
        cos_2d = np.cos(w1 * X + w2 * Y)
        ax = axes[i, j]
        ax.imshow(cos_2d, cmap="gray", vmin=-1, vmax=1)
        ax.set_xticks([])
        ax.set_yticks([])
        if i == len(w_values) - 1:
            ax.set_xlabel(f"{j}π/8", fontsize=7)
        if j == 0:
            ax.set_ylabel(f"{i}π/8", fontsize=7)

fig2.suptitle("2D Cosine Signals: cos(w1*x + w2*y), w1 & w2 in [0, pi] step pi/8", fontsize=12)
fig2.tight_layout()
fig2.savefig("exp3_cosine_2d_grid.png", dpi=150)

# Display BOTH figures (close Figure 1 if it opens sequentially, or view both if non-blocking)
plt.show()
print("Saved: exp3_cosine_1d.png and exp3_cosine_2d_grid.png")