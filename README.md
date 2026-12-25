![Eduard Lych, Electrical Engineering at DTU. A robotic arm types hello world.](./robot-arm.svg)

I’m an **MSc student in Electrical Engineering at DTU**. I build and test control systems on real robots. As a teaching assistant for Control Engineering 1, I helped students tune controllers and interpret their test runs.

I’m looking for a **part-time engineering role in the Copenhagen area**.

## Robotics and control

<table>
<tr>
<td width="29%"><a href="https://github.com/DoubelKiller/luna-mobile-robot"><img width="220" src="https://raw.githubusercontent.com/DoubelKiller/luna-mobile-robot/main/assets/hero.jpg" alt="Luna 44 approaching the junction between the straight and circular track"></a></td>
<td width="71%"><strong><a href="https://github.com/DoubelKiller/luna-mobile-robot">Luna 44 · Mobile robot control</a></strong> &nbsp; <code>C++</code> <code>PI control</code><br>
I wrote the Teensy 4.1 firmware and tuned the wheel-speed and turn-rate controllers. I compared one full run per strategy. Rounding both corners cut travel time by <strong>14.7%</strong> (10.79 to 9.20 s). Peak deviation from the marking rose by 1.2 mm according to odometry.<br>
<a href="https://github.com/DoubelKiller/luna-mobile-robot/tree/main/firmware">Firmware</a> · <a href="https://github.com/DoubelKiller/luna-mobile-robot/blob/main/analysis/floor_tests.csv">Run data</a> · <a href="https://github.com/DoubelKiller/luna-mobile-robot#reproduce-the-comparison">Run the checks</a></td>
</tr>
</table>

**[Keyboard robot](https://github.com/DoubelKiller/keyboard-robot-vision)** &nbsp; `Python` `OCR` `Inverse kinematics`  
I calibrated the wrist camera and wrote the code that turns key positions into joint angles. Our arm typed `hello world` with a stylus. [Replay two real photos](https://github.com/DoubelKiller/keyboard-robot-vision#run-the-demo) without a robot. [Pixel coordinates](https://github.com/DoubelKiller/keyboard-robot-vision/blob/main/keyboard.py) · [Kinematics](https://github.com/DoubelKiller/keyboard-robot-vision/blob/main/kinematics.py)

<table>
<tr>
<td width="29%"><a href="https://github.com/DoubelKiller/regbot-control-systems"><img width="220" src="https://raw.githubusercontent.com/DoubelKiller/regbot-control-systems/main/balance/assets/square.png" alt="RegBot’s logged path through the four turns"></a></td>
<td width="71%"><strong><a href="https://github.com/DoubelKiller/regbot-control-systems">RegBot · Balancing on two wheels</a></strong>   <code>MATLAB</code> <code>Simulink</code><br>
Our team used four feedback loops to keep RegBot upright through turns. In a separate straight run it reached <strong>1.98 m</strong> on a 2.00 m command.<br><a href="https://github.com/DoubelKiller/regbot-control-systems/tree/main/position">Position control</a> · <a href="https://github.com/DoubelKiller/regbot-control-systems/blob/main/position/replay.py">Replay the model</a></td>
</tr>
</table>

## Embedded systems

**[STM32 firmware · Space Adventures](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/space-adventures.md)** &nbsp; `Embedded C` `GPIO`  
I wrote the asteroid logic, digital joystick controls and menus. I fixed a bug that left a slot empty after a collision. A host test reproduced the failure and verified the fix. [My change](https://github.com/mammuen/space-invaders/commit/56fd64b72475d814fec183326fd3e34097cac16b) · [Host test](https://github.com/DoubelKiller/DoubelKiller/blob/main/checks/space-adventures.sh) · [Team repository](https://github.com/mammuen/space-invaders)

<table>
<tr>
<td width="29%"><a href="https://github.com/DoubelKiller/ecocar-electronics"><img width="220" src="https://raw.githubusercontent.com/DoubelKiller/ecocar-electronics/main/assets/ecocar.jpg" alt="Rear lights fitted to the carbon-fibre tail of the EcoCar"></a></td>
<td width="71%"><strong><a href="https://github.com/DoubelKiller/ecocar-electronics">DTU EcoCar · Rear lights</a></strong>   <code>PCB</code> <code>PWM</code><br>
Our team used one LED strip for running lights at 30% duty and braking at full power. We tested the board with simulated inputs.<br><a href="https://github.com/DoubelKiller/ecocar-electronics/blob/main/assets/pcb-layout.png">PCB layout</a> · <a href="https://github.com/DoubelKiller/ecocar-electronics/blob/main/verify.cpp">Firmware test</a></td>
</tr>
</table>

## Modelling and electronics

<table>
<tr>
<td width="29%"><a href="https://github.com/DoubelKiller/wind-turbine-control/tree/main/results"><img width="220" src="https://raw.githubusercontent.com/DoubelKiller/wind-turbine-control/main/figures/wind-2.png" alt="Wind input and simulated rotor speeds under two pitch controllers"></a></td>
<td width="71%"><strong><a href="https://github.com/DoubelKiller/wind-turbine-control">Wind turbine pitch control · BSc thesis</a></strong> &nbsp; <code>MATLAB</code> <code>Simulink</code><br>
I modelled a 5 MW turbine with a flexible tower and compared two PI pitch controllers. Across three simulated wind tests, my frequency-domain design reduced RMS rotor speed error by <strong>55–69%</strong> at the cost of <strong>18–26%</strong> more blade pitch travel.<br>
<a href="https://github.com/DoubelKiller/wind-turbine-control/tree/main/models">Simulink models</a> · <a href="https://github.com/DoubelKiller/wind-turbine-control/tree/main/results">Thesis figures</a> · <a href="https://github.com/DoubelKiller/wind-turbine-control#run-the-comparison">Run the comparison</a></td>
</tr>
</table>

<details>
<summary>How I checked the tower model</summary>

Steady-state tower deflection was 48.34 mm in simulation and 48.35 mm in the analytical calculation.

</details>

- **[FPGA rear lights and arithmetic](https://github.com/DoubelKiller/fpga-digital-design/tree/main/vhdl)** · VHDL on Basys 3. Simulation covered 144 controller cases and all 256 pairs of four-bit inputs. [Case study](https://github.com/DoubelKiller/fpga-digital-design/blob/main/vhdl/CASE-STUDY.md) · [Original repository](https://github.com/DoubelKiller/Lab3-Digital)
- **[FPGA vending machine](https://github.com/DoubelKiller/fpga-digital-design/blob/main/vending-machine/CASE-STUDY.md)** · Chisel and Verilog. A regression test exposes a one-cycle display error in the original group design. [Tests and revision](https://github.com/DoubelKiller/fpga-digital-design/tree/main/vending-machine)
- **[LabVIEW motor positioning](https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/LabVIEW%20Motor%20Positioning)** · Our team used optical feedback and PWM to slow a carriage as it approached a target.

<details>
<summary>Tools and coursework</summary>

- **Control and robotics** · MATLAB, Simulink, Python, NumPy, system identification and feedback control
- **Embedded systems** · C, C++, Teensy, STM32, UART, PWM and VHDL
- **Further coursework** · Model predictive control and Kalman filtering

</details>
