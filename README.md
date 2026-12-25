![Eduard Lych, Electrical Engineering at DTU. A robotic arm types hello world.](./robot-arm.svg)

I’m an **MSc student in Electrical Engineering at DTU** specialising in automation and robotics. I design feedback controllers in MATLAB and Simulink and write C++ firmware for robots. As a teaching assistant at DTU, I helped students tune controllers and interpret their test runs.

**Looking for part-time engineering work in Copenhagen** · [CV (PDF)](https://github.com/DoubelKiller/DoubelKiller/blob/main/Eduard-Lych-CV.pdf) · [Contact via GitHub (public issue)](https://github.com/DoubelKiller/DoubelKiller/issues/new)

## Selected projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/DoubelKiller/wind-turbine-control"><img width="100%" src="./art/turbine.svg" alt="5 MW turbine and the simulated rotor speed response of two pitch controllers"></a>
<p><strong><a href="https://github.com/DoubelKiller/wind-turbine-control">Wind turbine pitch control · BSc thesis</a></strong><br>
<code>MATLAB</code> <code>Simulink</code> <code>PI control</code></p>
<p>I modelled a 5 MW turbine with a flexible tower. In three wind simulations, my PI design cut RMS rotor speed error by <strong>55–69%</strong> compared with a second tuning. Blade pitch travel rose by 18–26%.</p>
<a href="https://github.com/DoubelKiller/wind-turbine-control/tree/main/models">Models</a> · <a href="https://github.com/DoubelKiller/wind-turbine-control#follow-up-study-with-40-new-wind-inputs">40 follow-up comparisons</a>
</td>
<td width="50%" valign="top">
<a href="https://github.com/DoubelKiller/luna-mobile-robot"><img width="100%" src="https://raw.githubusercontent.com/DoubelKiller/luna-mobile-robot/main/assets/hero.jpg" alt="Luna 44 at the junction between a straight and a circular track"></a>
<p><strong><a href="https://github.com/DoubelKiller/luna-mobile-robot">Luna 44 · Mobile robot control</a></strong><br>
<code>C++</code> <code>Teensy 4.1</code> <code>System identification</code></p>
<p>I identified the motor dynamics and tuned the wheel-speed and turn-rate controllers. In one run per strategy, rolling turns cut travel time from <strong>10.79 to 9.20 s</strong>. Peak deviation rose by 1.2 mm in odometry.</p>
<a href="https://github.com/DoubelKiller/luna-mobile-robot/tree/main/firmware">Firmware</a> · <a href="https://github.com/DoubelKiller/luna-mobile-robot#watch-the-first-corner">Watch the turn</a> · <a href="https://github.com/DoubelKiller/luna-mobile-robot/blob/main/analysis/floor_tests.csv">Run data</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/DoubelKiller/keyboard-robot-vision"><img width="100%" src="https://raw.githubusercontent.com/DoubelKiller/keyboard-robot-vision/main/examples/key-fit.jpg" alt="Wrist camera image with detected letters in teal and inferred key positions in amber"></a>
<p><strong><a href="https://github.com/DoubelKiller/keyboard-robot-vision">Keyboard robot · Vision and kinematics</a></strong><br>
<code>Python</code> <code>OpenCV</code> <code>OCR</code></p>
<p>I calibrated the wrist camera and wrote the code that converts key positions into joint angles. Our four-joint arm typed <strong>hello world</strong> with a stylus. The demo shows how to locate keys the camera can barely see.</p>
<a href="https://github.com/DoubelKiller/keyboard-robot-vision#run-the-demo">Replay two photos</a> · <a href="https://github.com/DoubelKiller/keyboard-robot-vision/blob/main/kinematics.py">Inverse kinematics</a>
</td>
<td width="50%" valign="top">
<p align="center"><a href="https://github.com/DoubelKiller/regbot-control-systems"><img width="81%" src="https://raw.githubusercontent.com/DoubelKiller/regbot-control-systems/main/balance/assets/regbot.jpg" alt="RegBot, the two-wheeled platform used in our balancing experiments"></a></p>
<p><strong><a href="https://github.com/DoubelKiller/regbot-control-systems">RegBot · Balancing on two wheels</a></strong><br>
<code>MATLAB</code> <code>Simulink</code> <code>Feedback control</code></p>
<p>Our team used four feedback loops to keep RegBot upright through turns. In a separate straight run it reached <strong>1.98 m</strong> on a 2.00 m command. We also investigated why the robot moved more slowly under load.</p>
<a href="https://github.com/DoubelKiller/regbot-control-systems/tree/main/balance">Balance tests</a> · <a href="https://github.com/DoubelKiller/regbot-control-systems/tree/main/position">Position control</a>
</td>
</tr>
</table>

## Electronics and embedded software

- **[FPGA design and verification](https://github.com/DoubelKiller/fpga-digital-design)** · [VHDL rear lights](https://github.com/DoubelKiller/fpga-digital-design/tree/main/vhdl) and a [Chisel vending machine](https://github.com/DoubelKiller/fpga-digital-design/tree/main/vending-machine). A 38,400-cycle test checks the fix for a one-clock display error.
- **[DTU EcoCar rear lights](https://github.com/DoubelKiller/ecocar-electronics)** · Our team used one LED strip for running lights at 30% duty and brake lights at full power. [PCB layout](https://github.com/DoubelKiller/ecocar-electronics/blob/main/assets/pcb-layout.png) · [Firmware test](https://github.com/DoubelKiller/ecocar-electronics/blob/main/verify.cpp)
- **[Space Adventures on STM32](https://github.com/DoubelKiller/DoubelKiller/blob/main/projects/space-adventures.md)** · I wrote the joystick controls, menus and asteroid logic in C. [My collision fix](https://github.com/mammuen/space-invaders/commit/56fd64b72475d814fec183326fd3e34097cac16b) · [Regression test](https://github.com/DoubelKiller/DoubelKiller/blob/main/checks/space-adventures.sh)
- **[LabVIEW motor positioning](https://github.com/DoubelKiller/DoubelKiller/tree/main/projects/LabVIEW%20Motor%20Positioning)** · Our team used optical feedback and PWM to slow a motorised carriage as it approached its target.
