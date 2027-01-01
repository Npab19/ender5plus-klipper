# Config backup

Snapshot of `/home/pcadmin/printer_data/config/` on the printer's Pi, as tuned and test-printed (December 2026).

| File | Purpose |
|---|---|
| `printer.cfg` | Top-level file: includes the others, plus the `SAVE_CONFIG` block (bed meshes `default` and `hot60`) |
| `mcu1.cfg` | Main board (SKR Mini E3 V3): X/Y/extruder, bed heater, fans, input shaper, mesh, screws, runout sensor, retraction |
| `mcu2.cfg` | Second board (SKR Mini E3 V2): dual Z steppers, BLTouch, `z_tilt` |
| `macros.cfg` | `PRINT_START`, `PRINT_END`, adaptive purge, `LEVEL_BED`, `SCREWS_CHECK`, load/unload filament |
| `heater_verify.cfg`, `dumps.cfg` | Included by `mcu1.cfg` (thermal runaway checks, debug macros) |
| `adxl.cfg` | USB RP2040 ADXL345 accelerometer: include **only** while it's plugged in (input-shaper testing) |
| `eddy.cfg` | Config for a BTT Eddy probe (not installed, kept for reference) |
| `moonraker.conf` | Moonraker: update manager, job queue, timelapse, webcam |
| `crowsnest.conf` | Webcam streamer |
| `KlipperScreen.conf` | Touchscreen (preheat presets) |
| `variables.cfg`, `sonar.conf` | Save-variables file and Wi-Fi keepalive (sonar) |

Not included: `mainsail.cfg` and `timelapse.cfg` are symlinks to files installed by MainsailOS / moonraker-timelapse and are recreated automatically.

## Restore

**From Mainsail (easiest):** Machine (left menu) → upload each file into the config folder, overwriting the existing ones, then click **FIRMWARE RESTART**.

**From SSH:**

```bash
git clone https://github.com/Npab19/ender5plus-klipper.git
cp ender5plus-klipper/config/* ~/printer_data/config/
sudo systemctl restart klipper moonraker
```

After a fresh OS install, also check:

- The two `serial:` lines in `mcu1.cfg` / `mcu2.cfg` match `ls /dev/serial/by-id/`. They are tied to the boards, so they normally stay the same.
- `mainsail.cfg` exists (MainsailOS ships it) and moonraker-timelapse is installed, or comment out `[include timelapse.cfg]`.
- Reinstall the e-stop recovery service from [`../system/`](../system/).
