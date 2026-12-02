import numpy as np
import matplotlib.pyplot as plt

# Constants
g = 9.81
mass = 500
initial_speed = 0  # m/s; the coaster starts from rest

# Distance along the track
distance = np.linspace(0, 1100, 1101)

# Create a track with a high starting point and lower hills afterward.
# Each tuple contains (center position, drop from the initial height, width).
def track_height(x):
    initial_height = 80
    hills = [
        (180, 25, 100),
        (390, 40, 120),
        (610, 18, 90),
        (800, 32, 110),
        (960, 12, 75),
    ]

    # Gaussian-shaped drops keep the whole track at or below its start height.
    drop = np.zeros_like(x, dtype=float)
    for center, drop_depth, width in hills:
        drop += drop_depth * np.exp(-((x - center) / width) ** 2)
    return initial_height - drop


height = track_height(distance)

# Energy calculations
start_height = height[0]

potential_energy = mass * g * height

total_energy = mass * g * start_height + 0.5 * mass * initial_speed**2

kinetic_energy = total_energy - potential_energy

# Clip tiny negative round-off values to zero before taking the square root.
speed = np.sqrt(np.maximum(0, 2 * kinetic_energy / mass))

# Find maximum speed
max_speed = np.max(speed)
max_index = np.argmax(speed)

# Create one figure with two graphs
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

# Track graph
ax1.plot(distance, height, color="green")
ax1.set_title("Roller Coaster Track")
ax1.set_ylabel("Height (m)")
ax1.grid()

# Speed graph
ax2.plot(distance, speed, color="blue")
ax2.set_title("Roller Coaster Speed")
ax2.set_xlabel("Distance (m)")
ax2.set_ylabel("Speed (m/s)")
ax2.grid()

plt.tight_layout()
plt.show()

# Results
print("Maximum speed =", round(max_speed,2), "m/s")
print("Occurs at distance =", round(distance[max_index]), "m")
