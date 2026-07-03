"""
atmosphere.py — Exponential atmosphere model.

Density model: rho(h) = rho0 * exp(-h / H)

Derivation sketch:
  Hydrostatic equilibrium:   dP/dh = -rho * g
  Ideal gas (isothermal):    P = rho * R_specific * T
  Combine -> drho/rho = -dh/H  with  H = R_specific*T/g
  Integrate -> rho(h) = rho0 * exp(-h/H)

The scale height H is the altitude over which density falls by a factor of e.
Isothermal + constant-g assumptions make this a first-order approximation,
standard for trajectory and aerocapture analysis.
"""

from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class Body:
    name: str
    rho0: float   # surface density [kg/m^3]
    H: float      # scale height [m]
    g: float      # surface gravity [m/s^2]
    R: float      # planetary radius [m] (for context / future orbital work)


# Reference values (commonly used approximations for engineering models)
MARS = Body(name="Mars", rho0=0.020, H=11_100.0, g=3.71, R=3_389_500.0)
EARTH = Body(name="Earth", rho0=1.225, H=8_500.0, g=9.81, R=6_371_000.0)


def density(altitude_m, body: Body = MARS):
    """Atmospheric density [kg/m^3] at a given altitude [m] (scalar or array)."""
    h = np.asarray(altitude_m, dtype=float)
    return body.rho0 * np.exp(-h / body.H)
