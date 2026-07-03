"""
run_simulation.py — Driver tying the modules together.

Example vehicle: a Mars entry capsule (roughly MSL/heatshield-class geometry).
Swap `body`, `k`, and vehicle params to reuse for aerocapture or Earth entry.
"""

from atmosphere import MARS, EARTH
from drag import ballistic_coefficient
from heating import K_MARS, K_EARTH
from plotting import plot_vs_velocity, plot_vs_altitude

# --- Vehicle & scenario parameters (Mars entry capsule, illustrative) ---
BODY = MARS
K = K_MARS
Cd = 1.6            # blunt hypersonic capsule
A = 15.9            # frontal area [m^2] (~4.5 m diameter heatshield)
MASS = 3000.0       # entry mass [kg]
NOSE_R = 2.25       # effective nose radius [m]

REF_ALTITUDE = 20_000.0   # altitude for the vs-velocity sweep [m]
REF_VELOCITY = 5500.0     # velocity for the vs-altitude sweep [m/s]

if __name__ == "__main__":
    beta = ballistic_coefficient(MASS, Cd, A)
    print(f"Body: {BODY.name}")
    print(f"Ballistic coefficient beta = {beta:.1f} kg/m^2")

    f1 = plot_vs_velocity(BODY, Cd, A, NOSE_R, K, REF_ALTITUDE,
                          outfile="plots_vs_velocity.png")
    f2 = plot_vs_altitude(BODY, Cd, A, NOSE_R, K, REF_VELOCITY,
                          outfile="plots_vs_altitude.png")
    print("Wrote:", f1, f2)
