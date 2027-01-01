# Calibration prints

Both files call `PRINT_START` / `PRINT_END`, so they do the full prep (heat, home, Z-tilt, adaptive mesh, purge). Upload them in Mainsail and press print. PLA, 0.6 mm nozzle.

## `pa_test_0.6mm_PLA.gcode`: pressure advance

17 lines, each printed slow (20 mm) → fast (40 mm) → slow (20 mm). Pressure advance goes from **0.000 (bottom line) to 0.080 (top)**, +0.005 per line. Tabs on the right mark 0.000 / 0.025 / 0.050 / 0.075.

Pick the line with even width through both speed changes: no blob where it slows down and no gap where it speeds up. Then set `pressure_advance` in `[extruder]` (`mcu1.cfg`) to that value. On this printer the result was **0.025**.

## `first_layer_60mm_0.6mm_PLA.gcode`: first layer / Z offset

A single 0.3 mm layer, 60 × 60 mm, centered on the bed. While it prints, adjust the Z offset live (touchscreen → Tune, or Mainsail's Z-offset buttons) until lines are flat and fused with no gaps and no rough ridges, then save. If the probe section lives in an include file, edit `z_offset` in `[bltouch]` (`mcu2.cfg`) directly: new value = old value − the live adjustment. Tuned value: **3.240**.
