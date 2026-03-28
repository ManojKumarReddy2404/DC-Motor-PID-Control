# DC Motor PID Control Simulation

## Project Overview
This project demonstrates the design and analysis of a PID (Proportional-Integral-Derivative) controller for a DC Motor system. The goal was to take an underperforming open-loop system and implement a feedback controller to achieve stability and zero steady-state error.

## System Model
The plant is modeled as a second-order transfer function:
$G(s) = \frac{1}{s^2 + 3s + 2}$

## Results
- **Open Loop:** Failed to reach the setpoint, settling at 0.5 (50% error).
- **PID Controlled:** Successfully reached the setpoint of 1.0 with a fast rise time.

![Comparison Graph](comparison_graph.png)

## Tools Used
- Python 3
- Control Systems Library
- Matplotlib & Numpy