# Creality Ender 5 Plus — Klipper Edition

Owner's guide and **full working backup** for this printer: Klipper configs, firmware for both mainboards, helper services and calibration test prints. If anything ever gets messed up, everything needed to put it back the way it was tuned is here.

> [!IMPORTANT]
> **A 0.6 mm nozzle is installed** (not the usual 0.4 mm). Use a 0.6 mm nozzle profile in your slicer. Good layer heights are 0.20–0.36 mm; 0.30 mm is the sweet spot.

📄 **[Owner's Guide (PDF)](docs/Ender5Plus_Owners_Guide.pdf)**: first-time setup, Wi-Fi, OrcaSlicer, macros, troubleshooting.

## What this printer is

| | |
|---|---|
| Build volume | 360 × 365 × 400 mm (about 14.2 × 14.4 × 15.7 in) |
| Firmware | [Klipper](https://www.klipper3d.org/) v0.14.0-18, [Moonraker](https://github.com/Arksine/moonraker), [Mainsail](https://docs.mainsail.xyz/) web UI, [KlipperScreen](https://klipperscreen.readthedocs.io/) touchscreen |
| Host | Raspberry Pi 3B+, MainsailOS (Debian 13), hostname `3d` → **http://3d.local** |
| Mainboards | `mcu`: BTT SKR Mini E3 **V3** (STM32G0B1) · `mcu2`: BTT SKR Mini E3 **V2** (STM32F103: Z motors + probe) |
| Toolhead | Micro Swiss NG direct drive, all-metal MK8 hotend, **0.6 mm nozzle**, 1.75 mm filament |
| Probe | BLTouch (offset X −48, Y −19), dual Z with `Z_TILT_ADJUST`, 7×7 adaptive mesh |
| Extras | Filament runout sensor, webcam (crowsnest) + timelapse |
| Slicer | **OrcaSlicer**: see [docs/orcaslicer-setup.md](docs/orcaslicer-setup.md) |

## Quick start

1. Power on (one switch runs the printer, Pi and screen). Wait about 1 minute.
2. Network: plug in Ethernet, **or** on the touchscreen tap **More → Network**, pick your Wi-Fi and enter the password.
3. Open **http://3d.local** (or the IP shown under More → Network) in a browser.
4. Set up OrcaSlicer with [these settings](docs/orcaslicer-setup.md) and print a calibration cube.

Full walkthrough: [Owner's Guide (PDF)](docs/Ender5Plus_Owners_Guide.pdf).

## Repository layout

| Folder | What's in it |
|---|---|
| [`config/`](config/) | Backup of `~/printer_data/config/` exactly as tuned (Klipper, Moonraker, KlipperScreen, crowsnest). [How to restore](config/README.md) |
| [`firmware/`](firmware/) | `make menuconfig` settings and compiled `klipper.bin` for both boards, plus flashing steps |
| [`system/`](system/) | `klipper-unwedge` service: auto-recovers Klipper if it hangs after an emergency stop |
| [`gcode/`](gcode/) | Calibration prints: pressure-advance line test, 60 × 60 mm first-layer square |
| [`docs/`](docs/) | Owner's guide, OrcaSlicer setup, tuning history |

## Current tuned values

| Setting | Value |
|---|---|
| Kinematics | `cartesian` |
| Max velocity / accel | 250 mm/s / 3300 mm/s² |
| Input shaper | X `mzv` 52.2 Hz · Y `ei` 58.0 Hz |
| Pressure advance | 0.025 (PLA, 0.6 mm) |
| BLTouch z_offset | 3.240 |
| Extruder rotation_distance | 7.711 (calibrated), run_current 0.65 A, spreadCycle |
| Firmware retraction | 0.8 mm @ 35 mm/s, no extra unretract |
| Hotend max temp | 275 °C |

History and reasons: [docs/tuning-history.md](docs/tuning-history.md).

## Known quirks

- **Don't update Klipper itself** through the Update Manager unless you need to. A big host update can require re-flashing both mainboards (see [`firmware/`](firmware/)). Mainsail, KlipperScreen and crowsnest updates are safe.
- The Raspberry Pi is powered from the printer's PSU through a 5 V buck converter into the GPIO 5 V pins. Keep the Pi's cooling fan connected.
- If an emergency stop happens mid-probe, `FIRMWARE_RESTART` can hang; the `klipper-unwedge` service restarts Klipper automatically within about 15 seconds.

## Help

- Klipper docs: <https://www.klipper3d.org/>
- Mainsail docs: <https://docs.mainsail.xyz/>
- OrcaSlicer wiki: <https://github.com/SoftFever/OrcaSlicer/wiki>
- Community: [r/klippers](https://www.reddit.com/r/klippers/), [r/ender5plus](https://www.reddit.com/r/ender5plus/)
