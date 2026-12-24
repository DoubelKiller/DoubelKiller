"""Recalculate selected design values for the balancing Regbot.

Uses printed data only. This is neither a controller nor a hardware test.
"""

import cmath
import math


def time_constants(omega, ni=None, alpha=None):
    """Return PI integral time and lead zero time in seconds, where given."""
    ti = ni / omega if ni is not None else None
    td = 1 / (math.sqrt(alpha) * omega) if alpha is not None else None
    return ti, td


def feedback_phase(omega, numerator_time, denominator_time):
    s = 1j * omega
    filt = (1 + numerator_time * s) / (1 + denominator_time * s)
    return math.degrees(cmath.phase(filt))


def main():
    wheel_ti, _ = time_constants(51.99, ni=2)
    tilt_ti, tilt_td = time_constants(96.98, ni=2, alpha=0.0085)
    print(f"Wheel PI   Ti = {wheel_ti:.4f} s")
    print(f"Tilt PI    Ti = {tilt_ti:.5f} s, Td = {tilt_td:.4f} s")

    phase = feedback_phase(100, 0.0007071, 0.1414)
    print(f"Speed feedback filter alone at 100 rad/s    {phase:.2f} deg")

    # Page 5 lists this design pair. Page 6 shows a different transfer function.
    alpha = 0.0014
    _, td = time_constants(100, alpha=alpha)
    print(f"Position from design pair    Td = {td:.4f} s, alpha*Td = {alpha*td:.6f} s")
    print("Position from printed block  Td = 0.55 s, alpha*Td = 0.08251 s")

    target, reported = 2.00, 1.98
    shortfall = target - reported
    print(f"Reported single run    {100*shortfall:.1f} cm short ({100*shortfall/target:.1f}%)")


if __name__ == "__main__":
    main()
