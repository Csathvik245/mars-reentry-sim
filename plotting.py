"""
plotting.py — Visualization layer. Kept separate from physics so the
atmosphere/drag/heating modules stay reusable (e.g. for aerocapture work).
"""

import numpy as np
import matplotlib.pyplot as plt

from atmosphere import density
from drag import drag_force
from heating import sutton_graves


def plot_vs_velocity(body, Cd, A, nose_radius, k, altitude_m,
                     v_range=(500, 7000), outfile="plots_vs_velocity.png"):
    """Drag force and heat flux vs velocity at a fixed altitude."""
    v = np.linspace(*v_range, 400)
    rho = density(altitude_m, body)
    Fd = drag_force(rho, v, Cd, A)
    q = sutton_graves(rho, v, nose_radius, k) / 1e4  # W/cm^2

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    ax[0].plot(v, Fd / 1e3, color="#c0392b", lw=2)
    ax[0].set(xlabel="Velocity [m/s]", ylabel="Drag force [kN]",
              title=f"Drag vs Velocity ({body.name}, h={altitude_m/1e3:.0f} km)")
    ax[0].grid(alpha=0.3)
    ax[1].plot(v, q, color="#d35400", lw=2)
    ax[1].set(xlabel="Velocity [m/s]", ylabel="Heat flux [W/cm$^2$]",
              title=f"Sutton-Graves Heat Flux vs Velocity ({body.name})")
    ax[1].grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(outfile, dpi=140)
    plt.close(fig)
    return outfile


def plot_vs_altitude(body, Cd, A, nose_radius, k, velocity,
                     h_range=(0, 120_000), outfile="plots_vs_altitude.png"):
    """Drag force and heat flux vs altitude at a fixed velocity."""
    h = np.linspace(*h_range, 400)
    rho = density(h, body)
    Fd = drag_force(rho, velocity, Cd, A)
    q = sutton_graves(rho, velocity, nose_radius, k) / 1e4  # W/cm^2

    fig, ax = plt.subplots(1, 2, figsize=(12, 4.5))
    ax[0].plot(Fd / 1e3, h / 1e3, color="#2980b9", lw=2)
    ax[0].set(xlabel="Drag force [kN]", ylabel="Altitude [km]",
              title=f"Drag vs Altitude ({body.name}, V={velocity:.0f} m/s)")
    ax[0].grid(alpha=0.3)
    ax[1].plot(q, h / 1e3, color="#8e44ad", lw=2)
    ax[1].set(xlabel="Heat flux [W/cm$^2$]", ylabel="Altitude [km]",
              title=f"Sutton-Graves Heat Flux vs Altitude ({body.name})")
    ax[1].grid(alpha=0.3)
    fig.tight_layout()
    fig.savefig(outfile, dpi=140)
    plt.close(fig)
    return outfile
