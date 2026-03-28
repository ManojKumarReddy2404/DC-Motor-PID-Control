import control as ctrl
import matplotlib.pyplot as plt
import numpy as np

# --- 1. Define the Motor (The Plant) ---
# G(s) = 1 / (s^2 + 3s + 2)
num = [1]
den = [1, 3, 2]
motor_system = ctrl.TransferFunction(num, den)

# --- 2. Define the PID Controller ---
# These are tuned values to ensure it hits 1.0 quickly
Kp = 15.0  # Proportional muscle
Ki = 10.0  # Integral memory (Eliminates the 0.5 error)
Kd = 2.0   # Derivative braking
pid_controller = ctrl.TransferFunction([Kd, Kp, Ki], [1, 0])

# --- 3. Create the Closed Loop (The "Eyes" of the system) ---
# This feeds the output back to the controller
closed_loop = ctrl.feedback(pid_controller * motor_system, 1)

# --- 4. Calculate Step Responses ---
t_open, y_open = ctrl.step_response(motor_system)
t_closed, y_closed = ctrl.step_response(closed_loop)

# --- 5. Generate Professional Plot ---
plt.figure(figsize=(10, 6))

# Plotting Open Loop
plt.plot(t_open, y_open, 'r--', label='Open Loop (Uncontrolled - Stuck at 0.5)')

# Plotting PID Controlled
plt.plot(t_closed, y_closed, 'b-', linewidth=2, label='Closed Loop (PID Controlled - Reaches 1.0)')

# Add a target line at 1.0
plt.axhline(y=1.0, color='g', linestyle=':', label='Target Speed (1.0)')

# Formatting for GitHub/Admissions
plt.title('DC Motor PID Control: System Performance Analysis', fontsize=14)
plt.xlabel('Time (seconds)', fontsize=12)
plt.ylabel('Motor Speed / Position', fontsize=12)
plt.legend(loc='lower right')
plt.grid(True, which='both', linestyle='--', alpha=0.7)

# Save the image for your GitHub "graphs" folder
plt.savefig('comparison_graph.png')
print("Graph saved as comparison_graph.png")

plt.show()