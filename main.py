import numpy as np
import matplotlib.pyplot as plt

theta = np.linspace(0, 2 * np.pi, 1000)
r = 1 + np.cos(5 * theta)

fig, ax = plt.subplots(subplot_kw={"projection": "polar"}, figsize=(7, 7))
ax.plot(theta, r, color="#c0392b", linewidth=1.8)
ax.fill(theta, r, color="#e74c3c", alpha=0.35)

ax.set_title("Polar Flower: r = 1 + cos(5θ)", va="bottom", fontsize=14, pad=20)
ax.set_rticks([])
ax.grid(color="gray", linestyle="--", linewidth=0.5, alpha=0.4)

plt.tight_layout()
plt.savefig("flower.png", dpi=150, bbox_inches="tight")
plt.show()
