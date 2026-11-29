# WThermostat – fork con nuova interfaccia web

🇬🇧 [English README](README.md)

Fork di [fashberg/WThermostatBeca](https://github.com/fashberg/WThermostatBeca)
(a sua volta fork di [klausahrenberg/WThermostatBeca](https://github.com/klausahrenberg/WThermostatBeca))
che aggiunge una **interfaccia web moderna** ai termostati Beca / Moes / BHT con modulo Wi-Fi ESP8266.
La logica del termostato e l'integrazione con MQTT e Home Assistant sono quelle del progetto originale.

<img src="docs/images/ui-home.png" alt="Nuova interfaccia web" width="360">

## Novità

* **Nuova pagina principale** su `http://<ip-del-termostato>/`:
  * quadrante da trascinare per impostare la temperatura (passi di 0,5°), tasti `−`/`+`
  * Automatico/Manuale, Acceso, Eco, Blocco tasti e "torna in automatico al cambio fascia"
  * **programma settimanale** (Lun–Ven, Sabato, Domenica) con barra colorata delle 24 ore, "copia su tutti",
    controllo degli orari e indicazione della prossima variazione
  * stato della connessione, aggiornamento automatico, tema chiaro e scuro, adatta al telefono
* **Pagine classiche** con lo stesso aspetto, collegate tra loro: da ogni pagina si torna alla nuova interfaccia.
* **Firmware in italiano e in inglese.**
* **Correzione** per i dispositivi programmati su un chip cancellato: impostazioni piene di `ÿÿÿ` e nessuna
  rete di configurazione dopo il secondo avvio.
* Nuovo endpoint JSON `GET /things/thermostat/schedules`.

Elenco completo (in inglese): [Changes.md](Changes.md).

## Download

Scarica dalla pagina [Releases](../../releases):

* `wthermostat-<versione>-it.bin` per l'italiano
* `wthermostat-<versione>-en.bin` per l'inglese

Accanto a ogni file c'è il suo controllo `.sha256`.

## Aggiornamento

Hai già WThermostat? Aggiorni dalla pagina web in circa un minuto, senza aprire il termostato:
**[docs/AGGIORNAMENTO.md](docs/AGGIORNAMENTO.md)**.

Hai ancora il firmware Tuya originale? Segui prima [Flashing.md](Flashing.md) (in inglese), poi aggiorna.

## Cosa è stato provato

* **Firmware italiano:** aggiornamento via Wi-Fi dalla 1.22.dev su un BHT-002-GBLW (riscaldamento a pavimento).
  Programma, rete, MQTT e impostazioni del termostato sono stati conservati, e la comunicazione con il
  microcontrollore del termostato funziona.
* **Entrambi i firmware:** compilati e controllati (intestazione dell'immagine, dimensione, testi della lingua).
  L'interfaccia è stata provata nel browser con un termostato simulato e su un Wemos D1 mini (ESP8266, senza
  microcontrollore).
* **Firmware inglese:** non è ancora stato provato su un termostato vero. Le segnalazioni sono benvenute.

## Compilarlo da sé

```sh
pip install platformio
git clone --recursive <questo repository>
python tools/build_release.py . <versione>      # -> build_output/release/wthermostat-<versione>-{en,it}.bin
```

Per lavorare all'interfaccia senza hardware: `python tools/mock_thermostat.py 8099 it` e apri `http://localhost:8099`.
Il sorgente dell'interfaccia è `ui/index.html`; `tools/make_ui_header.py` lo comprime in `WThermostat/WUiPage.h`.
La traduzione italiana delle pagine classiche è in `tools/translate_it.py`.

## Crediti e licenza

Tutto il codice del termostato, della rete e di MQTT è opera di
[Klaus Ahrenberg](https://github.com/klausahrenberg) e [fashberg](https://github.com/fashberg).
Questo fork aggiunge solo l'interfaccia web, la traduzione e una piccola correzione.
I repository originali non indicano una licenza, e all'autore è stato chiesto il permesso.
Nel frattempo considera questo fork come una proposta e fai riferimento ai progetti originali.
