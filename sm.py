import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Constants
g = 9.81  # Gravity (m/s²)

def simulate_projectile(v0, theta, t_total=5, dt=0.05):
    """Simulate projectile motion and return time, x, y positions."""
    theta_rad = np.radians(theta)
    v0x = v0 * np.cos(theta_rad)
    v0y = v0 * np.sin(theta_rad)
    
    t = np.arange(0, t_total, dt)
    x = v0x * t
    y = v0y * t - 0.5 * g * t**2
    y = np.where(y >= 0, y, np.nan)  # Remove negative values
    return t, x, y

# Set up the figure
fig, ax = plt.subplots(figsize=(10, 6))
ax.set_xlim(0, 50)
ax.set_ylim(0, 15)
ax.set_xlabel('Horizontal Distance (m)')
ax.set_ylabel('Vertical Distance (m)')
ax.set_title('Projectile Motion Animation 🚀')
ax.grid(True)
ax.axhline(0, color='k', linestyle='--')

# Initialize elements
projectile, = ax.plot([], [], 'ro', ms=10)
trajectory, = ax.plot([], [], 'b-', lw=2, alpha=0.5)
time_text = ax.text(0.02, 0.95, '', transform=ax.transAxes)

# Parameters
v0 = 20
theta = 45
t_total = 5

# Generate data
t, x, y = simulate_projectile(v0, theta, t_total)

# Animation function
def update(frame):
    # Update projectile (convert single values to 1-element lists)
    projectile.set_data([x[frame]], [y[frame]])
    
    # Update trajectory
    trajectory.set_data(x[:frame+1], y[:frame+1])
    
    # Update text
    time_text.set_text(f'Time: {t[frame]:.2f} s\nHeight: {y[frame]:.2f} m\nDistance: {x[frame]:.2f} m')
    
    return projectile, trajectory, time_text

# Create animation
ani = FuncAnimation(
    fig, 
    update, 
    frames=len(t), 
    interval=50,
    blit=True, 
    repeat=False
)

plt.tight_layout()
plt.show()
