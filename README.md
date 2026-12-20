![Eduard Lych, Electrical Engineering at DTU. A robotic arm types hello world.](./robot-arm.svg)

I’m an MSc student in Electrical Engineering at the **Technical University of Denmark (DTU)**. I build controllers for robots and use measurements to see how closely the hardware follows the model.

As a teaching assistant for **Control Engineering 1**, I helped students go from transfer functions to working robot controllers.

## Selected projects

### A robotic arm that types

I calibrated a camera, used OCR to locate keys and wrote Python code to translate their positions into joint angles. In the demo, the arm held a pen and typed `hello world` on a physical keyboard.

### Mobile robot control

I wrote firmware and estimated motor dynamics from measured wheel speeds. After tuning PI controllers for speed and turn rate, I ran repeated trials to compare two driving strategies on travel time and accuracy.

### Wind turbine pitch control

For my bachelor’s thesis, I modelled the NREL 5 MW turbine in MATLAB and Simulink. For one simulated wind profile, the faster PI controller reduced RMS rotor speed error by **55%** but increased total blade pitch travel by **24%**.

<details>
<summary>How I checked the tower model</summary>

I compared steady-state tower deflection in the simulation with an analytical calculation. The results were 48.34 mm and 48.35 mm respectively, a difference of 0.01 mm.

</details>

### DTU EcoCar electronics

I worked on the PCB, CAN bus communication and C/C++ firmware for the LED rear lights. Our team tested the circuit on a breadboard before moving to the PCB.

## Tools I use

- **Control** — MATLAB, Simulink, system identification, model predictive control and Kalman filters
- **Embedded systems** — C, C++, STM32, VHDL, UART, CAN and PWM
- **Modelling and electronics** — Python, NumPy, KiCad and LTspice

[View my digital electronics lab on GitHub](https://github.com/DoubelKiller/Lab3-Digital) · VHDL rear light controller for a Basys 3 board
