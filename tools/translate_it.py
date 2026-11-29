"""Italian translation of the classic WThermostat web pages (exact, checked replacements).

Usage: python tools/translate_it.py <source dir> [--reverse]
  (default: English -> Italian; --reverse: Italian -> English)
Each pair must match: either the English text is found (replaced) or the Italian one already is
(already translated). Anything else is reported and the script exits non-zero.
"""
import os
import sys

NET = "lib/WAdapter/WAdapter/WNetwork.h"
HTML = "lib/WAdapter/WAdapter/WHtmlPages.h"
BECA = "WThermostat/WBecaDevice.h"
CLOCK = "WThermostat/WClock.h"
LOG = "WThermostat/WLogDevice.h"

R = {
    HTML: [
        ("<html lang='en'>", "<html lang='it'>"),
        ('"Support Autodiscovery for Home Assistant using MQTT<br>"', '"Rilevamento automatico in Home Assistant tramite MQTT<br>"'),
        ('"Support MQTT"', '"Abilita MQTT"'),
        ('"Enable Fallback to AP-Mode if WiFi Connection gets lost"', '"Se il Wi-Fi si perde, crea la rete di configurazione (AP)"'),
        ('"Send all properties also in separate MQTT messages"', '"Invia ogni valore anche in messaggi MQTT separati"'),
        ('"Enable static IP configuration"', '"Usa un indirizzo IP statico"'),
        ("<button>Back to Home</button>", "<button>Torna alla home</button>"),
        ("Hint: You will loose all settings when Downgrading to WThermostat &lt; 1.23!<br>",
         "Nota: tornando a una versione di WThermostat precedente alla 1.23 si perdono tutte le impostazioni.<br>"),
        ("id=\"fw\">Update firmware</button>", "id=\"fw\">Carica firmware</button>"),
        ("(show password)", "(mostra password)"),
        ("<button type='submit'>Save configuration</button>", "<button type='submit'>Salva</button>"),
        ("<button type='submit'>Save config and reboot</button>", "<button type='submit'>Salva e riavvia</button>"),
        ("If you have any questions see documentation at<br>", "Documentazione (in inglese):<br>"),
        ("<small>Hint: Set this paramter to the same value which is confired at thermostat settings. Value between 1 and 5 degree Celsius, default is 1. If you do not have the Relay Hardware hack we need to know this \n\t\tsetting to calculate the state of the Heating Relay</small><br>",
         "<small>Usa lo stesso valore impostato nel menu del termostato: da 1 a 5 gradi, predefinito 1. Senza la modifica hardware del relè serve per calcolare quando il riscaldamento è acceso.</small><br>"),
    ],
    NET: [
        ('httpHeader(request, "Main");', 'httpHeader(request, "Menu");'),
        ('page->printf_P(HTTP_BUTTON, "", "get", F("← New interface"));', 'page->printf_P(HTTP_BUTTON, "", "get", F("← Nuova interfaccia"));'),
        ('page->printf_P(HTTP_BUTTON, "wifi", "get", F("Configure Network"));', 'page->printf_P(HTTP_BUTTON, "wifi", "get", F("Rete e MQTT"));'),
        ('String s("Configure ");', 'String s("Configura ");'),
        ('page->printf_P(HTTP_BUTTON, "firmware", "get", F("Update firmware"));', 'page->printf_P(HTTP_BUTTON, "firmware", "get", F("Aggiorna firmware"));'),
        ('page->printf_P(HTTP_BUTTON, "info", "get", "Info");', 'page->printf_P(HTTP_BUTTON, "info", "get", "Informazioni");'),
        ('page->printf_P(HTTP_BUTTON, "reset", "get", "Reboot");', 'page->printf_P(HTTP_BUTTON, "reset", "get", "Riavvia");'),
        ('F("Module will reset in a few seconds...")', 'F("Il dispositivo si riavvia tra pochi secondi...")'),
        ('httpHeader(request, F("Device Configuration"))', 'httpHeader(request, F("Configurazione"))'),
        ('httpHeader(request, F("Network Configuration"))', 'httpHeader(request, F("Rete e MQTT"))'),
        ('F("Hostname:")', 'F("Nome del dispositivo (hostname):")'),
        ('F("WiFi SSID (only 2.4G, name is case sensitive):")', 'F("Rete Wi-Fi (solo 2,4 GHz, rispetta maiuscole/minuscole):")'),
        ('F("WiFi password:")', 'F("Password Wi-Fi:")'),
        ('F("Static IP:")', 'F("IP statico:")'),
        ('F("Subnet Mask:")', 'F("Subnet mask:")'),
        ('F("MQTT Server:")', 'F("Server MQTT:")'),
        ('F("MQTT Port:")', 'F("Porta MQTT:")'),
        ('F("MQTT User:")', 'F("Utente MQTT:")'),
        ('F("MQTT Password:")', 'F("Password MQTT:")'),
        ("F(\"Topic, e.g.'therm/room':\")", "F(\"Topic, es. 'termostato/sala':\")"),
        ('this->restart(request, F("Settings saved."));', 'this->restart(request, F("Impostazioni salvate."));'),
        ('this->restart(request, F("Device settings saved."));', 'this->restart(request, F("Impostazioni del dispositivo salvate."));'),
        ('this->webReturnStatusPage(request, F("Device settings saved."), "");', 'this->webReturnStatusPage(request, F("Impostazioni del dispositivo salvate."), "");'),
        ('AsyncResponseStream* page = httpHeader(request, "Info");\n\t\t\tprintHttpCaption(page);',
         'AsyncResponseStream* page = httpHeader(request, "Informazioni");\n\t\t\tprintHttpCaption(page);'),
        ('F("Chip ID:")', 'F("ID chip:")'),
        ('F("Flash Chip ID:")', 'F("ID chip flash:")'),
        ('F("IDE Flash Size:")', 'F("Flash prevista dal firmware:")'),
        ('F("Real Flash Size:")', 'F("Flash reale:")'),
        ('F("IP address:")', 'F("Indirizzo IP:")'),
        ('F("MAC address:")', 'F("Indirizzo MAC:")'),
        ('F("Current WiFi RSSI:")', 'F("Segnale Wi-Fi:")'),
        ('F("Flash Chip size:")', 'F("Dimensione flash:")'),
        ('F("Current sketch size:")', 'F("Dimensione firmware:")'),
        ('F("Available sketch size:")', 'F("Spazio libero per aggiornamento:")'),
        ('F("Free heap size:")', 'F("Memoria libera:")'),
        ('F("Largest free heap block:")', 'F("Blocco di memoria più grande:")'),
        ('F("Heap fragmentation:")', 'F("Frammentazione memoria:")'),
        ('F("Uptime:")', 'F("Acceso da:")'),
        ('page->printf_P("%dd, %dh, %dm, %ds",', 'page->printf_P("%dg %dh %dm %ds",'),
        ('this->restart(request, F("Resetting was caused manually by web interface. "));', 'this->restart(request, F("Riavvio richiesto dall\'interfaccia web."));'),
        ('httpHeader(request, F("Firmware update"))', 'httpHeader(request, F("Aggiorna firmware"))'),
        ('page->print(F("Available sketch size: "));', 'page->print(F("Spazio disponibile: "));'),
        ('<h4>Main</h4>', '<h4>Generale</h4>'),
        ('this->restart(request, F("Update successful."));', 'this->restart(request, F("Aggiornamento completato."));'),
        ('webReturnStatusPage(request, reasonMessage, "ESP reboots now...");', 'webReturnStatusPage(request, reasonMessage, "Riavvio in corso...");'),
    ],
    BECA: [
        ("<h2>Schedules</h2>", "<h2>Programma</h2>"),
        ("<th>Period</th>", "<th>Fascia</th>"),
        ("<th>Workday/Days 1-5</th>", "<th>Feriali (giorni 1-5)</th>"),
        ("<th>Saturday/Day 6</th>", "<th>Sabato (giorno 6)</th>"),
        ("<th>Sunday/Day 7</th>", "<th>Domenica (giorno 7)</th>"),
        ('Time: <input type="text" name="%c%ch"', 'Ora: <input type="text" name="%c%ch"'),
        ('Temp: <input type="text" name="%c%ct"', 'Temp.: <input type="text" name="%c%ct"'),
        ('NAME_THERMOSTAT PROGMEM = "Thermostat";', 'NAME_THERMOSTAT PROGMEM = "termostato";'),
        ('TITLE_PAGE_SCHEDULE PROGMEM = "Configure Schedules";', 'TITLE_PAGE_SCHEDULE PROGMEM = "Programma settimanale";'),
        ('TITLE_PAGE_REINIT PROGMEM = "Reinit Thermostat";', 'TITLE_PAGE_REINIT PROGMEM = "Reinizializza termostato";'),
        ('PSTR("<td>Period %c</td>")', 'PSTR("<td>Fascia %c</td>")'),
        ('F("Schedules have been saved")', 'F("Programma salvato")'),
        ('F("Nothing has been changed")', 'F("Nessuna modifica")'),
        ('F("Reinitialized")', 'F("Termostato reinizializzato")'),
        ('F("Thermostat model:")', 'F("Modello di termostato:")'),
        ('F("Floor heating (BHT-002-GxLW)")', 'F("Riscaldamento a pavimento (BHT-002-GxLW)")'),
        ('F("Heating, Cooling, Ventilation (BAC-002-ALW)")', 'F("Riscaldamento, raffrescamento, ventilazione (BAC-002-ALW)")'),
        ('F("Temperature Precision (must match your hardware):")', 'F("Precisione temperatura (deve corrispondere al termostato):")'),
        ('F("0.5 (default for most Devices)")', 'F("0,5 (la più comune)")'),
        ('F("1.0 (untested)")', 'F("1,0 (non testata)")'),
        ('F("Relay connected to GPIO Inputs:")', 'F("Relè collegato al GPIO:")'),
        ('F("No Hardware Hack")', 'F("Nessuna modifica hardware")'),
        ('F("Heating-Relay at GPIO 5")', 'F("Relè riscaldamento su GPIO 5")'),
        ('F("Cooling-Relay at GPIO 5")', 'F("Relè raffrescamento su GPIO 5")'),
        ('F("Relay State Calculation: Deadzone/Deadband-Temperature (set here the same value as configured at Thermostat-Setup)")',
         'F("Isteresi (deadzone) in gradi, uguale a quella impostata sul termostato:")'),
        ('F("Floor Sensor enabled")', 'F("Sonda a pavimento")'),
        ('F("Switch back to Auto mode from manual at next schedule period change")', 'F("Dal manuale torna in automatico al cambio di fascia")'),
        ('F("Workday (1-5): Mon-Fri; Weekend (6 - 7): Sat-Sun")', 'F("Feriali (1-5): lun-ven; weekend (6-7): sab-dom")'),
        ('F("Workday (1-5): Sun-Thu; Weekend (6 - 7): Fri-Sat")', 'F("Feriali (1-5): dom-gio; weekend (6-7): ven-sab")'),
        ('F("Workday (1-5): Sat-Wed; Weekend (6 - 7): Thu-Fri")', 'F("Feriali (1-5): sab-mer; weekend (6-7): gio-ven")'),
        ('F("Workday (1-5): Fri-Tue; Weekend (6 - 7): Wed-Thu")', 'F("Feriali (1-5): ven-mar; weekend (6-7): mer-gio")'),
        ('F("Workday (1-5): Thu-Mon; Weekend (6 - 7): Tue-Wed")', 'F("Feriali (1-5): gio-lun; weekend (6-7): mar-mer")'),
        ('F("Workday (1-5): Wed-Sun; Weekend (6 - 7): Mon-Tue")', 'F("Feriali (1-5): mer-dom; weekend (6-7): lun-mar")'),
        ('F("Workday (1-5): Tue-Sat; Weekend (6 - 7): Sun-Mon")', 'F("Feriali (1-5): mar-sab; weekend (6-7): dom-lun")'),
        ('F("MCU-Initialized:")', 'F("Microcontrollore inizializzato:")'),
        ('F("MCU-ID:")', 'F("ID microcontrollore:")'),
        ('F("Device On:")', 'F("Acceso:")'),
        ('F("Current Temperature:")', 'F("Temperatura attuale:")'),
        ('F("Current Floor-Temperature:")', 'F("Temperatura pavimento:")'),
        ('F("Target Temperature:")', 'F("Temperatura obiettivo:")'),
        ('F("Current Mode:")', 'F("Modalità:")'),
        ('F("Schedules Mode:")', 'F("Programma:")'),
        ('F("Eco Mode:")', 'F("Eco:")'),
        ('F("Hold State:")', 'F("Stato mantenimento:")'),
        ('F("BAC-System Mode:")', 'F("Modalità impianto (BAC):")'),
        ('F("Fan Mode:")', 'F("Ventilazione:")'),
        ('F("Current Action:")', 'F("Azione attuale:")'),
        ('F("Current State:")', 'F("Stato attuale:")'),
        ('F("Last Heartbeat:")', 'F("Ultimo segnale dal microcontrollore:")'),
        ('F("Last Time Request:")', 'F("Ultima richiesta ora:")'),
        ('F("Last Time Sent:")', 'F("Ultimo invio ora:")'),
        ('page->print(" seconds ago");', 'page->print(" secondi fa");'),
        ('page->print("no pulse");', 'page->print("nessun segnale");'),
        ('page->print("never requested");', 'page->print("mai");'),
        ('"", F("Enabled"));', '"", F("Attivo"));'),
        ('HTTP_COMBOBOX_BEGIN, "Workday schedules:", "ws"', 'HTTP_COMBOBOX_BEGIN, "Giorni feriali:", "ws"'),
        ('(this->isMcuInitialized() ? "Yes" : "No")', '(this->isMcuInitialized() ? "Sì" : "No")'),
        ('(deviceOn->getBoolean() ? "Device On" : "Device Off")', '(deviceOn->getBoolean() ? "Sì" : "No")'),
        ('(ecoMode->getBoolean() ? "Eco On" : "Eco Off")', '(ecoMode->getBoolean() ? "Attivo" : "Disattivo")'),
    ],
    CLOCK: [
        ("See <a href=", "Come impostare fuso orario e ora legale: <a href="),
        ("for Howto set Timezone and Daylight-Savings\n", "(in inglese)\n"),
        ('NAME_CLOCK PROGMEM = "Clock";', 'NAME_CLOCK PROGMEM = "orologio";'),
        ('"NTP server:"', '"Server NTP:"'),
        ('"Timezone:"', '"Fuso orario (es. +01:00; 99 = usa le regole qui sotto):"'),
        ('"TimeRule switch to Daylight Saving Time:"', '"Regola passaggio all\'ora legale:"'),
        ('"TimeRule switch Back to Standard Time:"', '"Regola ritorno all\'ora solare:"'),
        ('F("Time-Valid:")', 'F("Ora valida:")'),
        ('F("Current local Time:")', 'F("Ora locale:")'),
        ('F("Current UTC-Offset:")', 'F("Differenza da UTC (s):")'),
        ('F("<tr><th>Last-NTP-Sync Try:</th><td>")', 'F("<tr><th>Ultimo tentativo NTP:</th><td>")'),
        ('page->printf("%d Seconds ago", (millis()-lastTry)/1000);', 'page->printf("%d secondi fa", (millis()-lastTry)/1000);'),
        ('page->printf("%d Seconds ago", (millis()-lastNtpSync)/1000);', 'page->printf("%d secondi fa", (millis()-lastNtpSync)/1000);'),
        ('page->print(F("Never"));', 'page->print(F("Mai"));'),
        ('F("Last-NTP-Sync with Success:")', 'F("Ultima sincronizzazione NTP:")'),
        ('(isValidTime()  ? "Yes" : "No")', '(isValidTime()  ? "Sì" : "No")'),
        ('F("Last-NTP-Sync Delta:")','F("Correzione all\'ultima sincronizzazione:")'),
    ],
    LOG: [
        ('NAME_LOGDEVICE PROGMEM = "Logging";', 'NAME_LOGDEVICE PROGMEM = "log";'),
        ('TITLE_PAGE_LIVEWEBLOG PROGMEM = "Live WebLog";', 'TITLE_PAGE_LIVEWEBLOG PROGMEM = "Log in tempo reale";'),
        ('Hints: Change LogLevel <a href="/logging" target="_l">here</a> and reinitialize Thermostat <a href="/thermostat_reinit" target="_l">there</a>. Use LogLevel Verbose to see all MCU communication.',
         'Suggerimenti: cambia il livello di log <a href="/logging" target="_l">qui</a> e reinizializza il termostato <a href="/thermostat_reinit" target="_l">qui</a>. Con il livello "Dettagliato" vedi tutta la comunicazione con il microcontrollore.'),
        ('F("MQTT Log Mode:")', 'F("Livello log MQTT:")'),
        ('F("Web Log Mode:")', 'F("Livello log web:")'),
        ('F("Logging Disabled")', 'F("Disattivato")'),
        ('F("Fatal Messages")', 'F("Solo errori fatali")'),
        ('F("Error Messages")', 'F("Errori")'),
        ('F("Warning Messages")', 'F("Avvisi")'),
        ('F("Notice Messages")', 'F("Informazioni")'),
        ('F("Trace Messages")', 'F("Traccia")'),
        ('F("Verbose Messages")', 'F("Dettagliato")'),
    ],
}


def main() -> None:
    base = sys.argv[1]
    reverse = "--reverse" in sys.argv[2:]
    problems = []
    for rel, pairs in R.items():
        if reverse:
            pairs = [(new, old) for old, new in pairs]
        path = os.path.join(base, rel)
        with open(path, encoding="utf-8", newline="") as f:
            text = f.read()
        crlf = "\r\n" in text
        if crlf:
            text = text.replace("\r\n", "\n")
        changed = 0
        for old, new in pairs:
            if old in text:
                text = text.replace(old, new)
                changed += 1
            elif new in text:
                pass  # already translated
            else:
                problems.append(f"{rel}: not found: {old[:70]!r}")
        if crlf:
            text = text.replace("\n", "\r\n")
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(text)
        print(f"{rel}: {changed}/{len(pairs)} replaced")
    if problems:
        print("\n".join(problems))
        sys.exit(1)


if __name__ == "__main__":
    main()
