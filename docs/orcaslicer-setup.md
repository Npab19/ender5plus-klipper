# OrcaSlicer setup

Download: <https://orcaslicer.com> (Windows, Mac, Linux).

## Printer

1. Printer dropdown → Add/Remove → **Generic Klipper Printer** (0.6 nozzle if offered).
2. **Basic information**
   - Printable area: **0,0 → 360 × 365**
   - Printable height: **400**
   - G-code flavor: **Klipper**
   - Use firmware retraction: **on** (Klipper: 0.8 mm @ 35 mm/s, tune live with `SET_RETRACTION`)
   - Thumbnails: `32x32/PNG, 300x300/PNG`
3. **Extruder**
   - Nozzle diameter: **0.6**
   - Layer height limits: **0.08 – 0.48**
   - Z-hop: **0.4 mm**, type Slope
4. **Motion ability**: max acceleration X/Y **3300**, travel **250 mm/s** (matches the printer's limits, so time estimates come out right).
5. **Machine G-code**

   Machine start G-code:
   ```
   SET_PRINT_STATS_INFO TOTAL_LAYER=[total_layer_count]
   PRINT_START BED=[bed_temperature_initial_layer_single] EXTRUDER=[nozzle_temperature_initial_layer]
   ```
   Machine end G-code:
   ```
   PRINT_END
   ```
   After layer change G-code:
   ```
   SET_PRINT_STATS_INFO CURRENT_LAYER={layer_num + 1}
   TIMELAPSE_TAKE_FRAME
   ```
   Don't add heating, homing or purge commands. `PRINT_START` heats the bed, homes, runs Z-tilt, meshes only the printed area, heats the nozzle parked beside the print, purges, and wipes.

6. **Connection**: Host type **Moonraker** (or Octo/Klipper), address `http://3d.local` or the printer's IP.

## Process

- Layer height **0.30**, first layer **0.30** (0.20 for finer detail)
- Others → **Exclude objects: on** (needed for the adaptive mesh and purge placement, and lets you cancel single objects)
- Pressure advance: **off** in the slicer (Klipper applies 0.025)

## Filament

| | Nozzle | Bed | Max volumetric speed |
|---|---|---|---|
| PLA | 210 °C | 60 °C | 12 mm³/s |
| PETG | 240 °C | 75 °C | 10 mm³/s |

The max volumetric speed limits Orca's fast default speeds to what the MK8 all-metal hotend can actually melt through a 0.6 mm nozzle.
