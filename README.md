# Mars Atmospheric Entry: Drag & Aerodynamic Heating Model

A modular, physics-based simulation of atmospheric drag and stagnation-point
heating for a blunt-body entry vehicle. Built around an exponential atmosphere
model, the standard drag equation, and the Sutton–Graves convective heat-flux
correlation. Defaults model a Mars entry capsule; the same modules support Earth.

## Physics modeled

- **Exponential atmosphere** - density vs. altitude from hydrostatic equilibrium
- **Drag force** - standard drag equation, F_d = ½ ρ V² C_d A
- **Aerodynamic heating** - Sutton–Graves stagnation-point convective heat flux

## Structure

| File | Responsibility |
|------|----------------|
| `atmosphere.py` | Exponential density model + planetary constants (Mars, Earth) |
| `drag.py` | Drag force, dynamic pressure, ballistic coefficient |
| `heating.py` | Sutton–Graves heat flux + gas-composition constants |
| `plotting.py` | Visualization layer (reusable) |
| `run_simulation.py` | Driver: set parameters, generate plots |

## Usage

```bash
pip install -r requirements.txt
python run_simulation.py
```

Produces drag and heat-flux plots vs. velocity and vs. altitude.

## Roadmap

- Trajectory integration (equations of motion) for full entry profiles
- Extension to aerocapture maneuver analysis

## Documentation

See the accompanying paper for full derivations and verification.
