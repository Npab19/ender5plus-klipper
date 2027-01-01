# klipper-unwedge (e-stop recovery)

**Problem:** if an emergency stop happens during a probe or homing move, Klipper keeps the interrupted command locked, and `FIRMWARE_RESTART` then hangs forever. Before this fix, the only way out was rebooting the Pi.

**Fix:** a small watchdog. While Klipper is in `shutdown`, it sends a harmless `M115` every 10 seconds. If Klipper answers, it does nothing (a normal e-stop; you still press FIRMWARE RESTART yourself). If there's no answer within 8 seconds, it's wedged, so the watchdog restarts the Klipper service. Then FIRMWARE RESTART works again. It never restarts firmware or moves anything on its own.

## Install

```bash
cp klipper-unwedge.py ~/klipper-unwedge.py
sudo cp klipper-unwedge.service /etc/systemd/system/
sudo systemctl daemon-reload
sudo systemctl enable --now klipper-unwedge
systemctl status klipper-unwedge
```

The service runs as user `pcadmin`. If your username differs, edit `User=` and the path in `ExecStart=`.
