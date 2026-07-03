"""
drag.py — Standard drag equation.

    F_d = 0.5 * rho * V^2 * Cd * A

Terms:
  0.5 * rho * V^2  -> dynamic pressure q [Pa], the KE per unit volume of the
                      oncoming flow; physically the "pressure" the body feels.
  Cd               -> drag coefficient (dimensionless), captures shape + flow
                      regime. Blunt hypersonic reentry bodies ~1.5-1.7.
  A                -> reference (frontal) area [m^2].

Ballistic coefficient beta = m / (Cd * A) is included as a convenience; it sets
how deeply a body penetrates the atmosphere before decelerating (high beta =>
deeper, hotter entry).
"""

import numpy as np


def dynamic_pressure(rho, velocity):
    """Dynamic pressure q = 0.5 * rho * V^2 [Pa]."""
    rho = np.asarray(rho, dtype=float)
    v = np.asarray(velocity, dtype=float)
    return 0.5 * rho * v**2


def drag_force(rho, velocity, Cd, A):
    """Drag force [N]. rho and velocity may be scalars or arrays."""
    return dynamic_pressure(rho, velocity) * Cd * A


def ballistic_coefficient(mass, Cd, A):
    """Ballistic coefficient beta = m / (Cd * A) [kg/m^2]."""
    return mass / (Cd * A)
