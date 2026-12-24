# Positioning a target carriage with LabVIEW

**DTU Electrical Engineering · Group 5 · Motor control, optical feedback and PWM**

On the original control panel, the operator enters **10 cm**. The position reads **0 cm**. How does the controller use that 10 cm error to move the carriage and bring it to a stop?

![LabVIEW panel showing a 10 cm target, zero position and a 10 cm difference](assets/labview.png)

*The team's LabVIEW panel. The top row separates the requested position, the optical estimate and their difference. The manual slider is centred on 2.5.*

## Why the control loop needs a position estimate

A timed motor command assumes that the same duration always produces the same travel. An optical sensor gives the controller evidence of how far the mechanism has actually moved. The team used LabVIEW to calibrate a zero, enter a target in centimetres and follow the estimated position through the move.

| Step | What changes | Why it matters |
| --- | --- | --- |
| Establish zero | The current position becomes the origin. | The target and feedback need the same reference. |
| Compare | Subtract the estimated position from the target. | The sign indicates which direction would reduce the error. |
| Approach | Reduce the drive command as the distance shrinks. | Less speed near the target reduces the risk of overshoot. |
| Stop | Return the command to neutral on arrival. | A new target can start the next move. |

![Original team diagram of LabVIEW, comparator, gate driver, bridge, motor and feedback sensors](assets/feedback.png)

*Follow the black arrows from LabVIEW up through the reference and PWM comparator, across to the motor and back along the sensor paths. The original drawing also includes a current signal. It does not specify a current-control law.*

## Why the centre of the slider matters

LabVIEW sets a reference that the circuit compares with a triangular waveform. The fraction of each period for which the comparator output is high is the PWM duty cycle. The gate driver controls the H-bridge, which can reverse the voltage across the DC motor. The optical sensor closes the position loop.

In this design, **50% duty is the neutral command**. For an ideal logic waveform switching between 0 and 5 V, its mean is 5 V times duty. At 50% the mean is 2.5 V. The diagram shows a separate 10 V motor rail. The mean logic voltage describes the control signal only.

![Three pulse trains with 30, 50 and 70 percent duty and their ideal average control voltages](assets/duty.svg)

*New illustration for this portfolio. The two sides of neutral command opposite directions. The poster does not assign a physical direction to the positive error sign.*

## What would demonstrate 1 mm accuracy?

The team reported a functioning prototype and set a **1 mm positioning goal**. The poster contains no independent series of final position measurements. An optical count can agree with the command while play in the mechanism still moves the carriage.

A follow-up test could approach the same target from both directions, measure the final carriage location with an independent scale and log signed error in millimetres. Mean error would show bias. The spread would show repeatability. The largest absolute error would test the 1 mm goal over the sampled moves.

## Reproduce the illustration

Run `python3 pwm.py` from this folder. The [calculation](pwm.py) compares a reference against an ideal triangle for 101 duty settings from 0% to 100%, then regenerates the figure. It models signal levels only. It does not predict physical stopping distance.

**Team and source** · DTU Group 5, *Shooting Range*, original engineering poster. Eduard Lych was part of the four-person team, which split the work between electronics and software. The poster shows the architecture and front panel. It does not include the LabVIEW source or an individual task list. The calculation and pulse diagram were added for this portfolio.
