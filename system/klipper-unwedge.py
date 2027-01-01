#!/usr/bin/env python3
"""klipper-unwedge: recover Klipper when an emergency stop during a probe/homing
move leaves the gcode lock held (FIRMWARE_RESTART then hangs forever).

While Klipper is in 'shutdown', send a harmless g-code every 10 s. In a normal
shutdown it answers instantly with an error. If it doesn't answer within 8 s,
Klipper is wedged: restart the klipper service via Moonraker. The printer then
shows its usual "press FIRMWARE_RESTART" state and the button works again.
Nothing moves and no heater turns on; the user still has to restart it.
"""
import json, time, logging, urllib.request

B = "http://127.0.0.1:7125"
logging.basicConfig(format="%(asctime)s %(message)s", level=logging.INFO)

def req(path, body=None, timeout=5, method=None):
    data = json.dumps(body).encode() if body is not None else (b"" if method == "POST" else None)
    r = urllib.request.Request(B + path, data=data, method=method,
                               headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(r, timeout=timeout))

def state():
    return req("/printer/info")["result"]["state"]

last_action = 0
while True:
    time.sleep(10)
    try:
        if state() != "shutdown" or time.time() - last_action < 60:
            continue
        try:
            req("/printer/gcode/script", {"script": "M115"}, timeout=8, method="POST")
        except urllib.error.HTTPError:
            continue            # answered with an error: normal shutdown, not wedged
        except Exception:
            if state() != "shutdown":
                continue
            logging.warning("Klipper wedged in shutdown (g-code lock held); restarting klipper service")
            req("/machine/services/restart?service=klipper", method="POST", timeout=30)
            last_action = time.time()
    except Exception as e:
        logging.info("poll error: %s", e)
