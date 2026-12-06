# Earth vs. Mars Aerodynamic Drag Lab

An interactive 2D physics simulation built in Python and Pygame that lets you test how gravity, air thickness, object shape, and mass affect falling objects on **Earth** versus **Mars**.

## Key Features
* **Dual Planetary Environments:** Switch instantly between **Earth** (thick atmosphere, strong gravity) and **Mars** (thin atmosphere, weaker gravity) with custom skies, drifting clouds/dust, and terrain.
* **4 Aerodynamic Shape Presets:** Test real-world drag profiles—**Streamlined Dart**, **Sphere**, **Cube**, and **Flat Plate / Parachute**—each using standard textbook drag coefficients ($C_d$).
* **Adjustable Mass & Drop Height:** Click anywhere in the sky to choose your starting drop height, and adjust object mass from `0.5 kg` to `20.0 kg` to observe how mass changes terminal velocity.
* **Live 4-Panel Telemetry HUD:** Real-time graphs tracking **Altitude**, **Vertical Velocity**, **Net Acceleration**, and **Air Drag Acceleration** frame by frame.
* **Procedural Sound Engine:** Built-in synthesized audio (`pygame.mixer`) that generates velocity-scaled ground impact thuds, air-rush sound effects, and UI clicks—no external `.wav` or `.mp3` files required.

## How the Physics Works
Instead of using static textbook shortcuts, the simulation updates forces continuously during the fall:
* **Altitude-Based Gravity:** Gravity weakens slightly the higher you drop the object from the planet's surface.
* **Atmospheric Density:** Air gets thinner with altitude based on each planet's surface air density and atmospheric scale height.
* **Quadratic Air Drag:** Air resistance increases with the square of the object's speed, its cross-sectional area, its shape's drag coefficient, and the surrounding air density.

## Controls
| Action | Mouse / Keyboard Control |
| :--- | :--- |
| **Set Drop Height & Position** | Left-click anywhere in the sky |
| **Drop Object** | `SPACE` or click **DROP** |
| **Reset to Start** | `R` or click **RESET** |
| **Switch Planet** | `E` (Earth) / `M` (Mars) or click planet buttons |
| **Select Shape** | `1` (Dart), `2` (Sphere), `3` (Cube), `4` (Plate) |
| **Adjust Mass (`±0.5 kg`)** | `Left` / `Right` Arrow keys or click `-0.5` / `+0.5` |
| **Exit Lab** | `ESC` or click **EXIT** |

## Project Structure
* `BBS.py` — Main application loop, UI control bar, and event handling
* `Quantity.py` — Physics kinematics, drag calculations, collision logic, and shape rendering
* `Constants.py` — Planetary constants, shape presets, colors, and pixel-to-meter scaling
* `Environment.py` & `Mars_Environment.py` — Earth and Mars sky gradients, clouds/dust, and terrain
* `PS.py` — Live 4-panel telemetry graphing HUD
* `SoundFx.py` — Procedural audio synthesizer for impacts, air rush, and UI feedback

## How to Run
1. Clone this repository:
   ```bash
   git clone [https://github.com/naledi-lawrence/earth-mars-drag-lab.git](https://github.com/naledi-lawrence/earth-mars-drag-lab.git)
   cd earth-mars-drag-lab