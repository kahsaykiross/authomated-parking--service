"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from math import sin, pi
def lambda_time(t: float, lambda0: float = 12.0, alpha: float = 0.5, T: float = 24.0) -> float:
    """Time-dependent arrival rate lambda(t) = lambda0 * (1 + alpha*sin(2*pi*t/T))."""
    return max(0.0, lambda0 * (1.0 + alpha * sin(2.0 * pi * t / T)))
