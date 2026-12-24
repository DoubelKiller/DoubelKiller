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
<td width="22%" align="center"><a href="https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/Luna%2044%20Mobile%20Robot"><img src="./projects/Luna%2044%20Mobile%20Robot/assets/luna-44.jpg" width="172" alt="Luna 44 differential-drive robot"></a></td>
<td width="78%"><strong><a href="https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/Luna%2044%20Mobile%20Robot">Luna 44 · Mobile robot control</a></strong> &nbsp; <code>Teensy 4.1</code> <code>System identification</code> <code>PI control</code><br>
I independently designed, programmed and tested both cornering strategies on Luna 44. I estimated the motor dynamics and tuned the wheel-speed and turn-rate PI controllers. I compared one full run per strategy. Rounding both corners cut travel time by <strong>14.7%</strong>, from 10.79 s to 9.20 s. Peak deviation from the marking increased by 1.2 mm in the odometry logs.</td>
</tr>
<tr>
<td width="22%" align="center"><a href="https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/EcoCar%20Rear%20Lights"><img width="172" src="./projects/EcoCar%20Rear%20Lights/assets/ecocar.jpg" alt="EcoCar rear lights in the workshop"></a></td>
<td width="78%"><strong><a href="https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/EcoCar%20Rear%20Lights">DTU EcoCar rear lights</a></strong> &nbsp; <code>C/C++ · PCB · PWM</code><br>
Our team combined four LED channels on one board. We used 30% duty for running lights and full duty for braking. We tested the lamps with simulated inputs. Vehicle CAN integration remained open.</td>
</tr>
<tr>
<td width="22%" align="center"><a href="https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/RegBot%20Position%20Control"><img width="172" src="./projects/RegBot%20Position%20Control/assets/position-test.png" alt="Measured and simulated position over time"></a></td>
<td width="78%"><strong><a href="https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/RegBot%20Position%20Control">RegBot · Stopping at 0.50 m</a></strong> &nbsp; <code>MATLAB · Simulink · PI control</code><br>
We identified a model from a 3 to 4 V motor step. On the floor the robot reached the target more slowly than the model predicted. The plots show how the position response changed when we moved the lead filter.</td>
</tr>
<tr>
<td width="22%" align="center"><a href="https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/RegBot%20Balance%20Control"><img width="172" src="./projects/RegBot%20Balance%20Control/assets/regbot.jpg" alt="The two-wheeled RegBot used for the experiments"></a></td>
<td width="78%"><strong><a href="https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/RegBot%20Balance%20Control">RegBot · Driving while balancing</a></strong> &nbsp; <code>Cascaded control · Robot testing</code><br>
Four control loops kept our robot upright through a series of turns. In a separate straight run it reached <strong>1.98 m</strong> on a 2.00 m command before returning.</td>
</tr>
<tr>
<td width="22%" align="center"><a href="https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/LabVIEW%20Motor%20Positioning"><img width="172" src="./projects/LabVIEW%20Motor%20Positioning/assets/feedback.png" alt="LabVIEW motor drive and optical feedback diagram"></a></td>
<td width="78%"><strong><a href="https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/LabVIEW%20Motor%20Positioning">Target carriage positioning</a></strong> &nbsp; <code>LabVIEW · PWM · H-bridge</code><br>
We used optical feedback to track the carriage and slow it near the target. Our LabVIEW panel shows the position error and a neutral command at 50% duty.</td>
</tr>
</table>

## Embedded projects on GitHub

- **[Space Adventures](https://github.com/mammuen/space-invaders)** · I wrote the asteroid logic, menus and digital joystick controls in C for our STM32 game. [Engineering case study](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/space-adventures.md)
- **[Digital Electronics 1](https://github.com/DoubelKiller/Lab3-Digital)** · Our team built a six-lamp controller and a four-bit adder in VHDL for Basys 3. Simulation covered 144 controller cases and all 256 input pairs for the adder. [Engineering case study](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/digital-electronics.md)
- **[Digital Electronics 2 · FPGA vending machine](https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/FPGA%20Vending%20Machine)** · Our team used Chisel on Basys 3 to manage credit, stock and a four-digit display. The case follows the last can through a sale and refill, then traces a one-clock display error. [Engineering case study](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/digital-electronics-2.md)

As a teaching assistant for **Control Engineering 1** at DTU, I helped students tune controllers and interpret how their robots responded.

<details>
<summary>Tools and methods</summary>

- **Control systems** — MATLAB, Simulink, system identification, model predictive control and Kalman filters
- **Embedded systems** — C, C++, STM32, VHDL, UART, CAN and PWM
- **Modelling and electronics** — Python, NumPy, KiCad and LTspice

</details>
