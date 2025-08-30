import math
import matplotlib.pyplot as plt

class Jet():
    def __init__(self, speed, direction, altitude):
        self.speed = speed
        self.direction = direction
        self.altitude = altitude

        # Convert direction angle to radians
        self.direction_rad = math.radians(direction)

        # Velocity components
        self.vx = speed * math.cos(self.direction_rad)
        self.vy = speed * math.sin(self.direction_rad)

        # Initial position
        self.x = 0
        self.y = altitude

    def simulate(self, dt=0.1):
        g = 9.81  # gravity in m/s^2
        xs, ys = [], []

        while self.y >= 0:  # simulate until it hits the ground
            xs.append(self.x)
            ys.append(self.y)

            # Update positions
            self.x += self.vx * dt
            self.y += self.vy * dt

            # Update vertical velocity
            self.vy -= g * dt

        return xs, ys

    def plot_trajectory(self):
        xs, ys = self.simulate()

        # Max height and range
        max_height = max(ys)
        range_distance = xs[-1]

        # Plot trajectory
        plt.plot(xs, ys, marker="o", label="Flight Path")

        # Mark max height
        plt.plot(xs[ys.index(max_height)], max_height, 'ro')
        plt.text(xs[ys.index(max_height)], max_height, f'Max Height: {max_height:.1f} m', color='red')

        # Mark range
        plt.plot(range_distance, 0, 'go')
        plt.text(range_distance, 0, f'Range: {range_distance:.1f} m', color='green')

        # Labels and grid
        plt.title("Jet Flight Trajectory")
        plt.xlabel("Distance (m)")
        plt.ylabel("Altitude (m)")
        plt.grid(True)
        plt.legend()
        plt.show()

if __name__ == "__main__":
    # User input
    speed = float(input("Enter speed (m/s): "))
    direction = float(input("Enter direction angle (degrees): "))
    altitude = float(input("Enter starting altitude (m): "))

    # Create Jet object and plot trajectory
    jet = Jet(speed=speed, direction=direction, altitude=altitude)
    jet.plot_trajectory()
