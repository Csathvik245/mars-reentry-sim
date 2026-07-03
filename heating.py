"""
heating.py — Sutton-Graves stagnation-point convective heat flux.

    q_dot = k * sqrt(rho / Rn) * V^3   [W/m^2]

Physics:
  - V^3 scaling: energy flux into the shock layer goes as (mass flux ~ rho*V)
    times (KE per mass ~ V^2) => rho * V^3. Heating grows far faster than drag,
    which only goes as V^2. This is why peak heating and peak deceleration occur
    at different points in an entry trajectory.
  - sqrt(1/Rn): a LARGER nose radius Rn LOWERS heat flux. Blunt bodies spread the
    bow shock and stand the hot shock layer off from the wall -> less heating.
    This is the reason entry capsules are blunt.
  - k: gas-composition constant (SI). Earth air vs Mars CO2 differ.

Constant k values (SI, q_dot in W/m^2):
  Earth air : 1.7415e-4
  Mars CO2  : 1.9027e-4
"""

import numpy as np

K_EARTH = 1.7415e-4
K_MARS = 1.9027e-4


def sutton_graves(rho, velocity, nose_radius, k=K_MARS):
    """
    Stagnation-point convective heat flux [W/m^2].

    rho          : local atmospheric density [kg/m^3] (scalar or array)
    velocity     : freestream velocity [m/s] (scalar or array)
    nose_radius  : effective nose radius Rn [m]
    k            : gas-composition constant (K_MARS or K_EARTH)
    """
    rho = np.asarray(rho, dtype=float)
    v = np.asarray(velocity, dtype=float)
    return k * np.sqrt(rho / nose_radius) * v**3


def to_w_per_cm2(q_dot_w_m2):
    """Convenience: convert W/m^2 to W/cm^2 (common in heating literature)."""
    return np.asarray(q_dot_w_m2, dtype=float) / 1.0e4
