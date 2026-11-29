# Aggiornare al fork con la nuova interfaccia web

🇬🇧 [English version](UPDATE.md)

Questa guida è per i termostati che hanno **già WThermostat** (versione di Klaus Ahrenberg o di fashberg).
L'aggiornamento si fa dalla pagina web del termostato, via Wi-Fi: non serve aprirlo.
Se il termostato ha ancora il firmware Tuya originale, segui prima [Flashing.md](../Flashing.md) (in inglese).

Tempo necessario: circa 5 minuti. L'aggiornamento vero e proprio dura una decina di secondi più il riavvio.

## 1. Prima di aggiornare

1. **Trova l'indirizzo del termostato.** Apri `http://<ip-del-termostato>/` nel browser. Se non conosci
   l'IP, cerca il nome del dispositivo nell'elenco del router.
2. **Controlla la versione attuale.** Apri **Info** (`http://<ip-del-termostato>/info`): la versione è in
   cima alla pagina.
   * Provato: aggiornamento dalla **1.22-fas** (1.22.dev).
   * Il codice originale converte le impostazioni anche da fashberg ≥ 1.14 e Klaus Ahrenberg ≥ 1.09, ma con
     questo fork non è stato provato.
3. **Annota le impostazioni.** Fai uno screenshot di queste pagine:
   * **Configure Network**: rete Wi-Fi, server, porta, utente e topic MQTT
   * **Configure Thermostat**
   * **Configure Schedules**

   Le password non vengono mostrate, quindi assicurati di conoscere quella del Wi-Fi e quella di MQTT.
   Di solito l'aggiornamento conserva tutto: gli screenshot sono solo una sicurezza in più.
4. **Controlla lo spazio libero.** Nella pagina Info, *Available sketch size* deve essere più grande del file
   del firmware (circa 460 KB). I termostati originali da 1 MB hanno circa 580 KB liberi.

## 2. Scarica il firmware

Dalla pagina [Releases](../../../releases) scarica **un solo** file:

* `wthermostat-<versione>-it.bin`: italiano
* `wthermostat-<versione>-en.bin`: inglese

Facoltativo: confronta il file con il `.sha256` pubblicato accanto.

* Windows (PowerShell): `Get-FileHash wthermostat-<versione>-it.bin`
* Linux/macOS: `sha256sum wthermostat-<versione>-it.bin`

## 3. Aggiorna

1. Apri `http://<ip-del-termostato>/firmware`, oppure premi **Update firmware** nel menu.
2. Scegli il file `.bin` scaricato e premi **Update firmware**.
3. Aspetta il messaggio **"Update successful"**. Il termostato si riavvia e torna in rete dopo 10–30 secondi.
   Durante l'aggiornamento il termostato continua a scaldare normalmente: si riavvia solo il modulo Wi-Fi.

In alternativa, da riga di comando:

```sh
curl -F "update=@wthermostat-<versione>-it.bin" http://<ip-del-termostato>/firmware
```

## 4. Dopo l'aggiornamento

1. Apri `http://<ip-del-termostato>/`: deve comparire la nuova interfaccia. Se vedi ancora lo stile vecchio,
   ricarica la pagina (il browser può tenere il vecchio foglio di stile in memoria fino a 15 minuti).
2. Apri **Informazioni** e controlla:
   * la versione è quella nuova
   * **Microcontrollore inizializzato** è *Sì*
   * l'ultimo segnale dal microcontrollore è di pochi secondi fa
3. Confronta il **programma settimanale** e le impostazioni di **Rete e MQTT** con i tuoi screenshot.
4. **Home Assistant**: cambia la temperatura dalla nuova pagina e controlla che Home Assistant la segua entro
   pochi secondi. Se arrivi da una versione precedente alla 1.23, la 1.23 originale ha cambiato il formato del
   rilevamento automatico di Home Assistant, quindi Home Assistant potrebbe ricreare le entità.

## Se qualcosa va storto

* **Dopo 2 minuti il termostato non risponde.** Potrebbe aver aperto la sua rete di configurazione.
  1. Collega il telefono alla rete Wi-Fi `WThermostat-<numero>` (password `12345678`).
  2. Apri `http://192.168.4.1` e premi **Configura Wi-Fi**.
  3. Reinserisci la tua rete Wi-Fi.

  Puoi anche forzare la modalità di configurazione dai tasti del termostato, come descritto in
  [Configuration.md](../Configuration.md) (in inglese).
* **"Not Enough Space" durante il caricamento.** Carica prima l'immagine `wthermostat-minimal` dalle
  [release originali](https://github.com/fashberg/WThermostatBeca/releases), poi questo firmware.
  Vedi [Flashing.md](../Flashing.md#not-enough-space).
* **Il dispositivo non si avvia più.** Riprogrammalo via seriale come descritto in [Flashing.md](../Flashing.md).
* **Tornare indietro.** Carica nello stesso modo il `.bin` della versione precedente. Tornando a una versione
  **precedente alla 1.23** si perdono tutte le impostazioni: è un limite del firmware originale.

## Cosa cambia e cosa no

| | |
|---|---|
| Logica del termostato, programma salvato nel termostato | invariati |
| Topic MQTT, rilevamento automatico di Home Assistant | invariati (formato 1.23) |
| Pagine classiche (`/config`, `/wifi`, `/thermostat`, …) | stesse funzioni, aspetto nuovo (in italiano nella versione `-it`) |
| `http://<ip-del-termostato>/` | nuova interfaccia (prima rimandava a `/config`) |
