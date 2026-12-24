"""Reconstruct the team's linear position model from its printed coefficients.

Python 3, standard library. No motor limits, friction, sample delays or raw logs.
"""

import argparse
import cmath
import csv
import math
import sys

K, POLE = 1.867, 3.757
KP, TI, TD, ALPHA = 5.7411, 1.065, 0.55, 0.15
WC, TARGET = 4.6942, 0.50


def loop(s):
    plant = K / (s * (s + POLE))
    pi = KP * (1 + 1 / (TI * s))
    lead = (1 + TD * s) / (1 + ALPHA * TD * s)
    return plant * pi * lead


def derivative(state, feedback):
    x, speed, integral, z = state
    # z is a low-pass copy of the signal applied to the lead block.
    signal = x if feedback else TARGET - x
    dz = (signal - z) / (ALPHA * TD)
    lead = z + TD * dz
    error = TARGET - lead if feedback else lead
    voltage = KP * (error + integral / TI)
    return speed, K * voltage - POLE * speed, error, dz


def advance(state, slope, dt):
    return tuple(x + dx * dt for x, dx in zip(state, slope))


def response(feedback, dt, duration=6):
    """Solve the continuous-time model using fourth-order Runge–Kutta."""
    state = (0.0, 0.0, 0.0, 0.0)
    yield state[0]
    for _ in range(round(duration / dt)):
        a = derivative(state, feedback)
        b = derivative(advance(state, a, dt / 2), feedback)
        c = derivative(advance(state, b, dt / 2), feedback)
        d = derivative(advance(state, c, dt), feedback)
        slope = [(p + 2*q + 2*r + t) / 6 for p, q, r, t in zip(a, b, c, d)]
        state = advance(state, slope, dt)
        yield state[0]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="write simulated positions to stdout")
    args = parser.parse_args()
    gain = loop(1j * WC)
    db = 20 * math.log10(abs(gain))
    margin = 180 + math.degrees(cmath.phase(gain))
    dt = 0.001
    forward = list(response(False, dt))
    feedback = list(response(True, dt))
    if args.csv:
        writer = csv.writer(sys.stdout)
        writer.writerow(["time_s", "reference_m", "forward_model_m", "feedback_model_m"])
        for i, (fwd, fb) in enumerate(zip(forward, feedback)):
            writer.writerow([f"{i*dt:.3f}", TARGET, f"{fwd:.8f}", f"{fb:.8f}"])
        return

    print(f"At {WC} rad/s, loop gain {db:.4f} dB and phase margin about {margin:.2f} deg")
    for mode, trace in [("Forward", forward), ("Feedback", feedback)]:
        peak = max(trace)
        print(f"{mode} lead, peak {peak:.4f} m at {trace.index(peak)*dt:.3f} s")


if __name__ == "__main__":
    main()
