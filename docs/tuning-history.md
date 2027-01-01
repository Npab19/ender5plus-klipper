# Tuning history (December 2026)

What was found and changed while getting the printer working again, with the reason for each change.

| Area | Before | After | Why |
|---|---|---|---|
| Kinematics | `hybrid_corexy` | `cartesian` | Stock Ender 5 Plus is cartesian. The wrong setting caused diagonal Y moves and off-center homing |
| BLTouch offset | X −27, Y −18 | **X −48, Y −19** | Re-measured with a tape mark after the kinematics fix |
| safe_z_home / z_tilt / mesh | old coordinates | home 228,200 · tilt 70,195 / 355,195 · mesh 15,15 → 305,340 | Recomputed for the new probe offset |
| Bed screws | corners 0.21 mm apart | within 0.09 mm | `SCREWS_TILT_CALCULATE` rounds |
| Bed mesh | 5 old profiles | `default` (cold, range 0.68 mm) + `hot60` | Re-meshed after leveling; old profiles deleted |
| Thermistor | wrong sensor type (reading about 12 °C low at 200 °C) | EPCOS 100K B57560G104F, max_temp 275 °C | Matches the installed sensor |
| PID | old values | re-tuned hotend and bed | Bed holds 60 °C ±0.2, hotend ±0.15 |
| Extruder | stealthChop, run_current 0.40 | spreadCycle, 0.65 A, rotation_distance 7.711 | stealthChop hurts pressure advance; current was sized for a different motor; 100 mm extrusion check |
| Input shaper | measured under wrong kinematics | X `mzv` 52.2 Hz · Y `ei` 58.0 Hz | Re-measured with the ADXL345. Y went 43 → 58 Hz after tightening the Y belts |
| max_accel | 5000 | **3300** | Klipper's recommendation for the Y shaper |
| Pressure advance | 0.044 | **0.025** | Line test (`gcode/pa_test_0.6mm_PLA.gcode`) |
| Z offset | 3.370 | **3.240** | Dialed in live on the first-layer square and test cubes |
| Firmware retraction | 1.0 mm + 1.0 mm extra unretract | 0.8 mm @ 35 mm/s, no extra | The extra unretract left blobs on the nozzle that got knocked into prints |
| Purge | stationary prime | heat parked at the purge spot, prime while moving, wipe back | Stops ooze and blobs landing on the print |
| Firmware | mcu v0.11, mcu2 v0.12 | both v0.14.0-18 | Fixes the "deprecated code" warnings. See `firmware/` |
| Legacy macros | Cura-era `start`, `end`, `Speed_*`, `Prep_Print` | removed | Duplicated `PRINT_START` / `PRINT_END` |
| E-stop hang | needed a Pi reboot | `klipper-unwedge` service | See `system/` |
| Pi power | separate adapter, then USB from a buck converter (4.7 V at the pins) | buck converter → GPIO 5 V pins (about 5.0 V) | Undervoltage dips and USB dropouts gone: a full print with zero errors |

Verified at the end with full calibration cube prints: clean first layer, no power or USB errors.
