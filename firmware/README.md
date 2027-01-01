# Firmware (Klipper v0.14.0-18)

Both mainboards run Klipper firmware built from the same version as the host (`~/klipper`, tag `v0.14.0-18-gf80637c29`). Re-flash only if Klipper reports an MCU version mismatch after a Klipper update.

| Board | Role | Build config | Binary | Flash method |
|---|---|---|---|---|
| BTT SKR Mini E3 **V3** (STM32G0B1, 8 KiB bootloader, 8 MHz crystal, USB PA11/PA12) | `mcu` (main) | `skr-mini-e3-v3.config` | `klipper-skr-mini-e3-v3.bin` | USB DFU (no SD card needed) |
| BTT SKR Mini E3 **V2** (STM32F103, 28 KiB bootloader, USB, startup pin `!PA14`) | `mcu2` (Z + probe) | `skr-mini-e3-v2.config` | `klipper-skr-mini-e3-v2.bin` | microSD card |

The prebuilt `.bin` files match v0.14.0-18. After a Klipper update, rebuild instead.

## Build

```bash
cd ~/klipper
make clean KCONFIG_CONFIG=/path/to/skr-mini-e3-v3.config
make KCONFIG_CONFIG=/path/to/skr-mini-e3-v3.config olddefconfig
make KCONFIG_CONFIG=/path/to/skr-mini-e3-v3.config
# result: ~/klipper/out/klipper.bin
```

The V2 config has `CONFIG_LOW_LEVEL_OPTIONS=y`. Without it, the `!PA14` startup pin is silently dropped.

## Flash the V3 (`mcu`) over USB

```bash
sudo systemctl stop klipper
# put the board into DFU mode by opening its serial port at 1200 baud:
python3 -c "import serial; serial.Serial('/dev/serial/by-id/usb-Klipper_stm32g0b1xx_27000A0010504B5735313920-if00', 1200).close()"
sleep 2; lsusb | grep 0483:df11        # should now show an STM DFU device
sudo dfu-util -d 0483:df11 -a 0 -s 0x08002000:leave -D out/klipper.bin
sudo systemctl start klipper
```

An `Error during download get_status` message at the end is normal; the board reboots into Klipper.

## Flash the V2 (`mcu2`) with a microSD card

With a FAT32 microSD card in the **V2 board's** slot:

```bash
sudo systemctl stop klipper
~/klipper/scripts/flash-sdcard.sh -f out/klipper.bin \
  /dev/serial/by-id/usb-Klipper_stm32f103xe_31FFD8055650303822692443-if00 btt-skr-mini-e3-v2
sudo systemctl start klipper
```

Manual alternative: copy the binary to the card as `firmware.bin`, insert it in the board, and power-cycle the printer. The file gets renamed to `FIRMWARE.CUR` when it flashes.
