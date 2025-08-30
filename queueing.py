"""
Author: Kahsay Kiross Meresa
Project: Automated Parking Service (APS)
Description: Educational prototype implementing APS concepts with queuing theory,
optimization, control, and communication.
"""

from dataclasses import dataclass

@dataclass
class MM1Metrics:
    rho: float
    L: float
    Lq: float
    W: float
    Wq: float

def mm1(lambda_rate: float, mu: float) -> MM1Metrics:
    if mu <= lambda_rate:
        # unstable; return infinities
        return MM1Metrics(rho=lambda_rate/mu if mu>0 else 1.0, L=float('inf'), Lq=float('inf'), W=float('inf'), Wq=float('inf'))
    rho = lambda_rate / mu
    L = rho / (1 - rho)
    Lq = rho**2 / (1 - rho)
    W = 1 / (mu - lambda_rate)
    Wq = rho / (mu - lambda_rate)
    return MM1Metrics(rho=rho, L=L, Lq=Lq, W=W, Wq=Wq)

@dataclass
class MMcMetrics:
    rho: float
    P0: float
    Lq: float
    L: float
    Wq: float
    W: float

def _erlang_c(lambda_rate: float, mu: float, c: int) -> float:
    # Erlang C formula (waiting probability)
    import math
    a = lambda_rate / mu
    rho = a / c
    summation = sum((a**n)/math.factorial(n) for n in range(c))
    last = (a**c) / (math.factorial(c) * (1 - rho))
    P0 = 1.0 / (summation + last)
    Pw = last * P0
    return Pw

def mmc(lambda_rate: float, mu: float, c: int) -> MMcMetrics:
    import math
    a = lambda_rate / mu
    rho = a / c
    if rho >= 1:
        return MMcMetrics(rho=rho, P0=0.0, Lq=float('inf'), L=float('inf'), Wq=float('inf'), W=float('inf'))
    Pw = _erlang_c(lambda_rate, mu, c)
    Lq = (Pw * a) / (c * (1 - rho))
    L = Lq + a
    Wq = Lq / lambda_rate if lambda_rate>0 else 0.0
    W = Wq + 1/mu
    # Compute P0 for completeness (from intermediate step)
    # Recompute P0
    summation = sum((a**n)/math.factorial(n) for n in range(c))
    last = (a**c) / (math.factorial(c) * (1 - rho))
    P0 = 1.0 / (summation + last)
    return MMcMetrics(rho=rho, P0=P0, Lq=Lq, L=L, Wq=Wq, W=W)
