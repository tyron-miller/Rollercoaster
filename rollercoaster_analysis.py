import numpy as np
import matplotlib.pyplot as plt

# Constants
g = 9.81
mass = 500

# Distance along the track
distance = np.linspace(0, 1000, 1001)

# Create a track using sine waves
height = 80 + 25*np.cos(distance/100)

# Energy calculations
start_height = height[0]

potential_energy = mass * g * height

total_energy = mass * g * start_height

kinetic_energy = total_energy - potential_energy

speed = np.sqrt(2 * kinetic_energy / mass)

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