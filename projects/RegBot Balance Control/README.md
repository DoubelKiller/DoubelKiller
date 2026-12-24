# RegBot · Driving while balancing

> [Open the maintained project and its automated checks](https://github.com/DoubelKiller/regbot-control-systems/tree/main/balance). This copy preserves the original portfolio links.

**DTU 34721 · Linear Control Design 1** &nbsp; / &nbsp; Cascaded control, MATLAB, Simulink, robot missions

A two-wheeled robot has to move its wheels just to stay upright. What happens when those same wheels also have to steer through four corners or stop at a precise point?

![Sofia, the team's white DTU RegBot, photographed among white flowers.](assets/regbot.jpg)

*Sofia, our RegBot, on the cover of the team report.*

We split the problem into four feedback loops and a filter. We then asked the robot to drive a rounded square and, in a separate run, stop at **2.00 m**. The team reported reaching **1.98 m** on the outward leg of the straight-line test, before the return command.

## Two tests on the robot

| Turning while balancing | Stopping while balancing |
| --- | --- |
| ![Logged X–Y trace of a rounded square with a small mismatch where the path closes.](assets/square.png) | ![Logged X–Y trace showing a short backward movement and an almost straight forward run.](assets/straight.png) |
| We commanded **0.7 m/s** and four 90° turns with a **0.2 m radius**. The arcs are intentional. The ends of the trace do not quite meet. | The trace extends back to roughly **−0.2 m** as the robot finds its balance. It then runs almost straight along the X axis. |

The reported outward position falls **2 cm short**, or **1% of the target distance**. This figure uses the endpoint stated in the report. The initial backward motion means the wheels travelled farther than the outward X coordinate suggests. We would need repeated runs and an independent position measurement to estimate repeatability and absolute accuracy.

## How a position request reaches the motors

Imagine the robot approaching its target. The position loop asks it to slow down. The speed loop changes the requested lean angle. The tilt loop then moves the wheels under the body to catch it as it decelerates.

| Stage | What it does | Why we chose it |
| --- | --- | --- |
| Position | Converts distance error into a speed request | In simulation, a proportional controller alone overshot the stop. Filtering the feedback softened the approach. |
| Speed | Converts a speed error into a tilt request | The proportional gain and feedback filter reduced oscillations during a change of speed. |
| Tilt | Reacts to the difference between requested and measured lean | Integral action corrects persistent tilt error. Lead compensation shapes the response around crossover. |
| Post-integrator | Shapes the signal between tilt and wheel speed | The team used a gain of −1 to account for the sign of this part of the model. |
| Wheel speed | Uses a PI controller to drive the wheels | Integral action helps remove a remaining speed error under sustained load. |

## Where the simulations changed the design

| Tilt response | Position response |
| --- | --- |
| ![Simulated tilt step with the red forward configuration peaking above the target and the green feedback configuration rising gradually.](assets/tilt-response.png) | ![Simulated position step with blue proportional control overshooting and green feedback compensation approaching the target smoothly.](assets/position-response.png) |
| Moving compensation into feedback made the green response slower and removed the prominent peak. On the robot the team still observed a small tilt overshoot. | The blue proportional response passes the target and has to correct. The green trace shows why we favoured a gentler approach. |

| Speed feedback | A separate prefilter experiment |
| --- | --- |
| ![Simulated speed response under proportional control in blue and filtered feedback in red.](assets/speed-response.png) | ![Velocity step simulation with a reduced initial dip after adding the red reference prefilter.](assets/prefilter.png) |
| The red curve shows how much the feedback filter reduced the oscillations seen with proportional control alone. A small initial dip remains. | Smoothing the incoming request reduced the dip further. We tried this **only in simulation** after the robot tests. |

## Check the design numbers

[check_design.py](check_design.py) is a new Python 3 calculation based on the team report. It uses the standard library and runs without the robot.

```bash
python3 check_design.py
```

The calculation recovers integral times of **38.5 ms** for the wheel loop and **20.62 ms** for the tilt loop. It also highlights two details that matter for anyone rebuilding the controller.

- The speed filter labelled “P-Lead-fb” in the plot has a longer denominator time constant than numerator time constant. The printed filter alone contributes about **−81.9°** at 100 rad/s.
- The outer position design on page 5 implies a lead time of **0.2673 s**. The transfer function on page 6 uses **0.55 s**. The robot configuration would be needed to confirm which settings ran on the hardware.

<details>
<summary>Original RegBot mission snippets</summary>

The turning test starts with a timed segment, then alternates turns and distance commands.

```text
vel=0.7, bal=1, topos=0.0, log=15 : time=2
vel=0.7, tr=0.2 : turn=90
vel=0.7 : dist=1
vel=0.7, tr=0.2 : turn=90
vel=0.7 : dist=1
vel=0.7, tr=0.2 : turn=90
vel=0.7 : dist=1
vel=0.7, tr=0.2 : turn=90
```

The position test first gives the robot time to balance.

```text
vel=1.2, bal=1, topos=0.0, log=15 : time=2
vel=1.2, topos=2 : time=3
vel=1.2, topos=0.0 : time=2
```

These excerpts assume the original course configuration and omit the controller setup.

</details>

---

**Credits** · Eduard Lych and three teammates at DTU. The photograph, plots, settings and mission snippets come from our joint report *Balance Controller Design for Regbot*, pp. 1–6.
