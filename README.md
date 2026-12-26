# Eduard Lych · Control systems and robotics

I’m an MSc Electrical Engineering student at the Technical University of Denmark (DTU), specialising in automation and robot technology. I tune feedback controllers in MATLAB and Simulink, write C++ firmware for robots and use Python to compare models with measurements.

**Looking for a student assistant role in the Copenhagen area · 15–20 hours per week**  
[One-page CV](./Eduard-Lych-CV.pdf) · [Contact me through a public GitHub issue](https://github.com/DoubelKiller/DoubelKiller/issues/new) · Please leave personal details out of issues.

## Selected projects

| Project | What I tested | What changed |
| --- | --- | --- |
| [5 MW wind turbine](https://github.com/DoubelKiller/wind-turbine-control) · Individual BSc thesis | I compared two PI pitch tunings on a flexible-tower model. | Across three simulations, the frequency-domain design cut RMS speed error by **55–69%** and increased pitch travel by **18–26%**. [40 more wind inputs](https://github.com/DoubelKiller/wind-turbine-control#follow-up-study-with-40-new-wind-inputs) |
| [Luna 44](https://github.com/DoubelKiller/luna-mobile-robot) · Embedded control | I identified the motor dynamics, tuned the PI loops and compared stopping at corners with turning while moving. | **10.79 → 9.20 s** in one floor run per strategy. Peak deviation from the marking increased by **1.2 mm** in odometry. [Watch the turn](https://github.com/DoubelKiller/luna-mobile-robot#watch-the-first-corner) |
| [Keyboard robot](https://github.com/DoubelKiller/keyboard-robot-vision) · Team project | I calibrated the wrist camera and wrote the code that maps keys to joint angles. A fitted grid locates keys with obscured labels. | The estimated shift for H was **20.32 mm** for a measured **20 mm** move. Both photos also informed calibration. [Replay the photos](https://github.com/DoubelKiller/keyboard-robot-vision#run-the-demo) |

**Try a project without hardware.** Run `python3 replay.py` in the turbine repository or `make check` in Luna with Python 3 and a C++17 compiler. The [vision demo](https://github.com/DoubelKiller/keyboard-robot-vision#run-the-demo) also needs Tesseract and the listed Python packages.

## More work with teams

- [RegBot](https://github.com/DoubelKiller/regbot-control-systems) · We used cascaded feedback for balance and tested position control under load. The Python model shows how moving a lead filter changes overshoot.
- [STM32 regression test](./checks/space-adventures.sh) · I implemented the digital joystick input, menu navigation and asteroid respawn logic in our team project. The host test checks 32 input patterns and compares two versions of the respawn code.
- [Motor positioning](./projects/LabVIEW%20Motor%20Positioning/) · Our team used optical feedback and a PWM drive. The Python model illustrates the neutral command.
- [FPGA verification](https://github.com/DoubelKiller/fpga-digital-design/actions/workflows/ci.yml) · Our team built a six-lamp controller in VHDL. The verification checks 144 state and input combinations, including braking during a turn.
- [EcoCar lighting test](https://github.com/DoubelKiller/ecocar-electronics/blob/main/verify.cpp) · Our team built a rear-light prototype. The desktop test covers red outputs and the visible hazard timer in a firmware excerpt.

As a teaching assistant in Control Engineering 1 at DTU, I helped students tune controllers and interpret their test runs.

[![Illustration of the keyboard robot project](./robot-arm.svg)](https://github.com/DoubelKiller/keyboard-robot-vision)
