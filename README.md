![Eduard Lych, Electrical Engineering at DTU. A robotic arm types hello world.](./robot-arm.svg)

### [Keyboard robot](https://github.com/terezeRafajova/34753-robotics-project-group3) &nbsp; `Python` `OCR` `Inverse kinematics`

Our robot at the **Technical University of Denmark** had to find the right keys even when we moved the keyboard between runs. I calibrated the camera and wrote the Python code that converted key positions into joint angles. In our demo, the arm typed `hello world` with a pen.

## Control systems and electronics

<table>
<tr>
<td width="22%" align="center"><img src="./art/pitch-control.svg" width="172" alt="Wind turbine rotor"></td>
<td width="78%"><strong>Wind turbine pitch control</strong> &nbsp; <code>MATLAB</code> <code>Simulink</code><br>
For my bachelor’s thesis, I modelled the NREL 5 MW turbine. Under one simulated wind profile, faster PI tuning reduced RMS rotor speed error by <strong>55%</strong> but increased blade pitch travel by <strong>24%</strong>.
<details><summary>How I checked the tower model</summary>
Simulated steady-state tower deflection was 48.34 mm. An analytical calculation gave 48.35 mm, a difference of 0.01 mm.
</details></td>
</tr>
<tr>
<td width="22%" align="center"><img src="./art/mobile-robot.svg" width="172" alt="Mobile robot following a path"></td>
<td width="78%"><strong>Mobile robot control</strong> &nbsp; <code>System identification</code> <code>PI control</code><br>
I wrote firmware for Luna, estimated motor dynamics from wheel speeds and tuned the speed and turn rate controllers. I then compared travel time and accuracy across repeated runs with two driving strategies.</td>
</tr>
<tr>
<td width="22%" align="center"><img src="./art/rear-light.svg" width="172" alt="Rear light circuit with a 30% duty cycle"></td>
<td width="78%"><strong>DTU EcoCar rear lights</strong> &nbsp; <code>C/C++</code> <code>CAN</code> <code>PWM</code><br>
I worked on the PCB, CAN bus and firmware for the LED rear lights. At a 30% duty cycle, I calculated an average strip current of <strong>49 mA</strong>, down from 162 mA at full brightness.</td>
</tr>
</table>

## Embedded projects on GitHub

- **[Space Adventures](https://github.com/mammuen/space-invaders)** · I wrote the asteroid logic, menus and digital joystick controls in C for our STM32 game. [Engineering case study](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/space-adventures.md)
- **[Digital Electronics 1](https://github.com/DoubelKiller/Lab3-Digital)** · Our team built a six-lamp controller and a four-bit adder in VHDL for Basys 3. Simulation covered 144 controller cases and all 256 input pairs for the adder. [Engineering case study](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/digital-electronics.md)
- **[Digital Electronics 2 · FPGA vending machine](https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/fpga-vending-machine)** · Our team used Chisel on Basys 3 to manage credit, stock and a four-digit display. The case follows the last can through a sale and refill, then traces a one-clock display error. [Engineering case study](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/digital-electronics-2.md)

As a teaching assistant for **Control Engineering 1** at DTU, I helped students tune controllers and interpret how their robots responded.

<details>
<summary>Tools and methods</summary>

- **Control systems** — MATLAB, Simulink, system identification, model predictive control and Kalman filters
- **Embedded systems** — C, C++, STM32, VHDL, UART, CAN and PWM
- **Modelling and electronics** — Python, NumPy, KiCad and LTspice

</details>
