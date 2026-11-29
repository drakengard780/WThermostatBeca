# Updating to the web UI fork

🇮🇹 [Versione italiana](AGGIORNAMENTO.md)

This guide is for thermostats that **already run WThermostat** (Klaus Ahrenberg's or fashberg's version).
The update is done from the thermostat's own web page over Wi-Fi; you do not need to open the device.
If your thermostat still has the original Tuya firmware, first follow [Flashing.md](../Flashing.md).

Time needed: about 5 minutes. The update itself takes about 10 seconds plus a reboot.

## 1. Before updating

1. **Find the thermostat's address.** Open `http://<thermostat-ip>/` in a browser. If you don't know the IP,
   look for the device name in your router's list of connected devices.
2. **Check your current version.** Open **Info** (`http://<thermostat-ip>/info`): the version is at the top
   of the page.
   * Tested: update from **1.22-fas** (1.22.dev).
   * The original code also migrates settings from fashberg ≥ 1.14 and Klaus Ahrenberg ≥ 1.09, but this
     has not been tested with this fork.
3. **Write down your settings.** Take screenshots of these pages:
   * **Configure Network**: Wi-Fi name, MQTT server, port, user and topic
   * **Configure Thermostat**
   * **Configure Schedules**

   Passwords are not shown on these pages, so make sure you know your Wi-Fi and MQTT passwords.
   The update normally keeps everything; the screenshots are only a safety net.
4. **Check the free space.** On the Info page, *Available sketch size* must be larger than the firmware file
   (about 460 KB). Original 1 MB devices have about 580 KB free.

## 2. Download

From the [Releases](../../../releases) page, download **one** file:

* `wthermostat-<version>-en.bin`: English
* `wthermostat-<version>-it.bin`: Italian

Optional: check the file against the `.sha256` file published next to it.

* Windows (PowerShell): `Get-FileHash wthermostat-<version>-en.bin`
* Linux/macOS: `sha256sum wthermostat-<version>-en.bin`

## 3. Update

1. Open `http://<thermostat-ip>/firmware`, or click **Update firmware** in the menu.
2. Choose the `.bin` file you downloaded and click **Update firmware**.
3. Wait for **"Update successful"**. The thermostat reboots and is back on the network after about 10–30 seconds.
   The thermostat keeps heating normally during the update: only the Wi-Fi module restarts.

Command line alternative:

```sh
curl -F "update=@wthermostat-<version>-en.bin" http://<thermostat-ip>/firmware
```

## 4. After updating

1. Open `http://<thermostat-ip>/`: you should see the new interface. If you still see the old look,
   reload the page (the old style sheet may be cached for up to 15 minutes).
2. Open **Info** and check:
   * the version is the new one
   * **MCU initialized** is *Yes*
   * the last heartbeat is a few seconds ago
3. Check the **weekly schedule** and the **Network & MQTT** settings against your screenshots.
4. **Home Assistant**: change the temperature from the new page and check that Home Assistant follows within
   a few seconds. If you come from a version older than 1.23, the original 1.23 release changed the Home
   Assistant autodiscovery format, so Home Assistant may re-create the entities.

## If something goes wrong

* **The thermostat is not reachable after 2 minutes.** It may have opened its setup network.
  1. Connect a phone to the Wi-Fi network `WThermostat-<number>` (password `12345678`).
  2. Open `http://192.168.4.1` and tap **Set up Wi-Fi**.
  3. Enter your Wi-Fi again.

  You can also force the setup mode from the thermostat buttons, as described in [Configuration.md](../Configuration.md).
* **"Not Enough Space" during upload.** Flash the `wthermostat-minimal` image from the
  [original releases](https://github.com/fashberg/WThermostatBeca/releases) first, then this firmware.
  See [Flashing.md](../Flashing.md#not-enough-space).
* **The device does not boot at all.** Flash it over the serial port as described in [Flashing.md](../Flashing.md).
* **Going back.** Upload the previous `.bin` the same way. Downgrading to a version **older than 1.23**
  erases all settings: this is a limitation of the original firmware.

## What changes and what doesn't

| | |
|---|---|
| Thermostat logic, schedules stored in the thermostat | unchanged |
| MQTT topics, Home Assistant autodiscovery | unchanged (1.23 format) |
| Classic pages (`/config`, `/wifi`, `/thermostat`, …) | same functions, new look |
| `http://<thermostat-ip>/` | new interface (it used to redirect to `/config`) |
