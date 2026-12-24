# RegBot · Stopping at half a metre

> [Open the maintained project and its automated checks](https://github.com/DoubelKiller/regbot-control-systems/tree/main/position). This copy preserves the original portfolio links.

**DTU 34721 · Linear Control Design 1** &nbsp; / &nbsp; System identification, MATLAB, Simulink, hardware testing

The two motors turned at different speeds under the same voltage. To make the robot stop at **0.50 m**, our team measured how each wheel responded, built a model from both wheels and used position feedback to decide how hard to drive the motors.

![A measured yellow position trace approaches 0.50 m while both model traces cross the target and peak near 0.53 m.](assets/position-test.png)

*The experiment.* The black dashed line marks the target. The two predictions agree closely with each other. The yellow trace from the robot takes longer to arrive and shows no visible overshoot. That difference is where the model gets interesting.

## Finding a model from the wheels

We applied two voltage steps with the wheels off the floor. The first step took the motors from rest to 3 V. We used the **3 V to 4 V** transition for the fit, so the wheels were already moving when we measured their response.

![The recorded left and right wheel speeds in blue with smooth first-order fits overlaid.](assets/wheel-step.png)

*The bench test.* Both wheels settle near the same speed, but their traces differ. Averaging the measurements gave us a single model for forward motion. It also hid differences between the motors that could affect steering.

The team fitted the velocity response and integrated it once to predict position.

$$
G_v(s) = \frac{1.867}{s+3.757}
\qquad
G_x(s) = \frac{G_v(s)}{s}
$$

The fitted time constant is about **0.266 s**. On the floor the motors also have to accelerate the chassis. That load could help explain the slower rise in the experiment. A second identification run under load would test that explanation.

## Why the location of the lead filter matters

Proportional control reacts to the current error. Integral action accumulates persistent error. In our simulation the PI controller alone carried the robot well past the target. We added a lead filter to change how the loop responds near its crossover frequency.

| Four simulated designs | Frequency response of the selected loop |
| --- | --- |
| ![The dotted red PI curve has the greatest overshoot. The purple feedback-lead curve rises more gradually.](assets/controllers.png) | ![Loop gain crosses zero decibels at 4.69 radians per second with 75 degrees of phase margin.](assets/loop-gain.png) |
| The purple curve has the smallest peak of the four normalized steps. | At the point where the loop gain reaches 0 dB, the model has about 75° of phase margin. |

With lead in the **forward path**, a sudden change in the target passes through the lead filter. With lead in **feedback**, only the measured position passes through it. The loop gain stays the same, yet the robot receives a gentler initial command with feedback lead.

| Model parameter | Value |
| --- | ---: |
| Proportional gain | 5.7411 |
| Integral time | 1.065 s |
| Lead time | 0.550 s |
| Lead pole-to-zero time ratio | 0.15 |
| Design crossover | 4.6942 rad/s |

## Replay the model

[replay.py](replay.py) is a new Python 3 reconstruction from the coefficients in the team report. It uses the standard library. The second command writes both predicted position traces at 1 ms intervals.

```bash
python3 replay.py
python3 replay.py --csv > predictions.csv
```

| Lead location | Predicted peak for a 0.50 m step | Time of peak |
| --- | ---: | ---: |
| Forward path | 0.5463 m | 1.488 s |
| Feedback path | 0.5285 m | 2.466 s |

These values come from the continuous linear model. The step size is a numerical choice. The original measurements survive here as figures, so the plots support a visual comparison only.

<details>
<summary>Original RegBot mission snippets</summary>

The team recorded the wheel response using this sequence.

```text
vel=3, log=2 : time=0.5
vel=4 : log=0
```

The position test used a half-metre target.

```text
vel=0.0, log=10.0: time=0.1
vel=3.0, topos=0.5: log=0
```

The snippets preserve the course setup and assume its existing controller configuration.

</details>

---

**Credits** · Eduard Lych and three teammates at DTU. The figures, parameters and mission snippets come from our joint report *Black Box and Pi-Lead Controller Modelling*, pp. 2–4.
