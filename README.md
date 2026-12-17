# 🛰️ Termin Monitor - Orbital Control

![Version](https://img.shields.io/badge/Version-3.7-00cae3.svg)
![Status](https://img.shields.io/badge/Status-Operational-00ff00.svg)

---

## 🇩🇪 Deutsch: Übersicht

Ein Kontrollzentrum für Termine, Fristen und Zeitfenster. Optimiert für die Desktop-Verwaltung in `index.html`, für passive E-Ink-Dashboards über `display.html` sowie für read-only-Ansichten im Hochformat auf dem iPad (`ipad.html`) und dem iPhone (`iphone.html`), mit direkter GitHub-Cloud-Synchronisation.

### 🚀 Kernfunktionen

- **Echtzeit-Sync:** Speichert Daten direkt im GitHub-Repository über die REST API.
- **Backup & Restore:** Lokale JSON-Snapshots erstellen und mit einem Klick wiederherstellen.
- **Duale Ansicht:** Wechsel zwischen Monitor-Liste und grafischem Kalender.
- **Intelligente Sortierung:** Vor einer Startzeit nach START, danach nach ENDE/Fälligkeit sortiert.
- **Tages-Trenner:** Termine werden nach ihrem relevanten Tag gruppiert. Beim Übergang zum nächsten Tag zeigt eine deutlich sichtbare Datums-Trennlinie, wo der neue Tag beginnt.
- **Überfälligkeits-Zähler:** Nach Ablauf bleibt ein Termin klar als `FÄLLIG` markiert und zeigt zusätzlich die bereits verstrichene Zeit an, z. B. `ÜBERFÄLLIG SEIT 02d 05:18:00`.
- **Monate & Resttage:** Zusätzlich zum Countdown wird die verbleibende Zeit als volle Monate und Resttage angezeigt.
- **Dringlichkeits-Markierung:** In `display.html`, `ipad.html` und `iphone.html` wird ein Termin ohne Startzeit erst in der letzten Stunde vor der Fälligkeit rot markiert. Fällige und überfällige Termine bleiben rot, laufende Termine mit Startzeit gelb.
- **Smart Filtering:** LIVE-Erkennung, Archiv-Funktion und dynamische Tag-Filter.
- **Rich Text & Checklisten:** Unterstützt Fettdruck, Kursivschrift, Unterstreichung, Durchstreichung, farbige Notizen und strukturierte Checklisten.
- **Notiz-Tabellen:** In `ipad.html` und `iphone.html` werden Notizzeilen, deren Spalten mit Tabulatoren getrennt sind (z. B. aus einer Tabelle kopiert), als echte Tabelle dargestellt. Die erste Spalte ist linksbündig, Zahlen stehen rechtsbündig in gleich breiten Ziffern, eine Kopfzeile ohne Ziffern wird farbig abgesetzt, und bei zu wenig Platz lässt sich die Tabelle seitlich scrollen. Dadurch bleibt die Ausrichtung auch in Safari unabhängig von der Schriftart sauber.
- **ICS-Import:** Importiert Termine aus `.ics`-Kalenderdateien; einzelne Einträge können vor dem Import ausgewählt werden.
- **Display-Optimierung:** Separate, bewusst minimalistische `display.html` für E-Ink- und passive Bildschirme.
- **Mobile Ansichten:** `ipad.html` und `iphone.html` zeigen die Termine read-only im Hochformat, mit Live-Uhr und Sync-Hinweis (jeweils mit Sekunden). `iphone.html` ist einspaltig aufgebaut. Die Termine selbst werden ohne Sekunden dargestellt.
- **Wiederholungslogik:** Täglich, wöchentlich mit festen Tagen, zweiwöchentlich, monatlich per Datum, monatlich per Wochentag, quartalsweise (alle 3 Monate, mit Monatsende-Schutz, z. B. 31.01. → 30.04.), halbjährlich und jährlich.

### 🖥️ Hauptansicht und Displays

| Bereich | `index.html` | `display.html` | `ipad.html` | `iphone.html` |
|---|---|---|---|---|
| Zweck | Verwalten, erstellen und bearbeiten | Passive, reine Anzeige (E-Ink) | Read-only, iPad Hochformat | Read-only, iPhone Hochformat |
| Login | Token-Login erforderlich | Kein Login | Kein Login | Kein Login |
| Ansicht | Monitor, Kalender, Editor, Filter | Reduzierte Terminübersicht | Terminliste mit Uhr und Sync-Hinweis | Einspaltige Terminliste mit Uhr und Sync-Hinweis |
| Aktualisierung | Live-Countdown im Sekundentakt | Datenabruf und Anzeigeaktualisierung alle 60 Sekunden | Datenabruf alle 20 s, Listenaufbau alle 15 s, Countdown jede Sekunde | Datenabruf alle 20 s, Listenaufbau alle 15 s, Countdown jede Sekunde |
| Zeitangaben der Termine | Mit Sekunden | Ohne Sekunden | Ohne Sekunden | Ohne Sekunden |
| Tages-Trenner | Ja | Ja, für E-Ink vereinfacht | Ja | Ja |
| Überfälligkeits-Zähler | Ja, sekundengenau | Ja, im Minutenraster | Ja, im Minutenraster | Ja, im Minutenraster |
| Rote Markierung vor Fälligkeit | Nein | Letzte Stunde | Letzte Stunde | Letzte Stunde |
| Tabellen in Notizen (Tabulator-Spalten) | Nein | Nein | Ja | Ja |

---

## 🇺🇸 English: Overview

A control center for appointments, deadlines, and time windows. It is optimized for desktop management in `index.html`, passive E-Ink dashboards via `display.html`, and read-only portrait views on iPad (`ipad.html`) and iPhone (`iphone.html`), with direct GitHub cloud synchronization.

### 🚀 Key Features

- **Real-Time Sync:** Persists data directly to a GitHub repository through the REST API.
- **Backup & Restore:** Create local JSON snapshots and restore them with one click.
- **Dual Interface:** Toggle between the Monitor List and a graphical Calendar.
- **Intelligent Sorting:** Sorts by START before an item begins, then by END/deadline afterwards.
- **Day Separators:** Groups appointments by their relevant day and adds a clear date separator when the next day starts.
- **Overdue Counter:** After an item expires, it remains visibly marked as `DUE` and additionally shows elapsed overdue time, for example `OVERDUE FOR 02d 05:18:00`.
- **Months & Remaining Days:** Shows complete months and remaining days alongside the countdown.
- **Urgency Highlight:** In `display.html`, `ipad.html`, and `iphone.html`, an appointment without a start time turns red only during the last hour before its deadline. Due and overdue items stay red; running items with a start time stay yellow.
- **Smart Filtering:** LIVE detection, archiving, and dynamic tag filters.
- **Rich Text & Checklists:** Supports bold, italic, underline, strikethrough, colored notes, and structured checklists.
- **Note Tables:** In `ipad.html` and `iphone.html`, note lines whose columns are separated by tab characters (for example copied from a table) are rendered as a real table. The first column is left-aligned, numbers are right-aligned with fixed-width digits, a header row without digits is highlighted, and the table scrolls horizontally if space is tight. This keeps the alignment clean in Safari regardless of the font.
- **ICS Import:** Imports appointments from `.ics` calendar files, including pre-import item selection.
- **Display Optimization:** A separate, deliberately minimalist `display.html` for E-Ink and passive screens.
- **Mobile Views:** `ipad.html` and `iphone.html` show appointments read-only in portrait mode, with a live clock and sync status (both with seconds). `iphone.html` uses a single-column layout. The appointments themselves are shown without seconds.
- **Recurrence Logic:** Daily, weekly with fixed weekdays, biweekly, monthly by date, monthly by weekday, quarterly (every 3 months, with month-end protection, e.g. Jan 31 → Apr 30), half-yearly, and yearly.

---

## 📁 Dateistruktur / File Structure

```text
├── index.html       # Haupt-Editor + Monitor + Kalender; Token-Login erforderlich
├── display.html     # Passive E-Ink-/Dashboard-Anzeige; read-only, kein Login
├── ipad.html        # Read-only-Ansicht für das iPad im Hochformat; kein Login
├── iphone.html      # Read-only-Ansicht für das iPhone im Hochformat (einspaltig); kein Login
├── termine.json     # Datenbank: JSON-Array mit allen Terminen
└── README.md        # Diese Dokumentation
```

---

## 📜 Versions-Historie / Version History

### **v1.0 - The Core (Basis)**

- **DE:** Grundlegendes Listing, lokale Speicherung, einfaches Design.
- **EN:** Basic listing, local storage, simple design.

### **v2.0 - Orbital Sync**

- **DE:** Einführung der GitHub-API-Anbindung für Cloud-Sync. PIN-Login-System integriert.
- **EN:** Introduction of GitHub API cloud synchronization and an integrated PIN login system.

### **v3.0 - Tactical UI**

- **DE:** Neues „Orbital“-Dark-Design, Countdown-Timer und Tag-System.
- **EN:** New Orbital dark design, countdown timers, and tag system.

### **v3.1 - Calendar & Rich Text**

- **DE:** Kalenderansicht und erweiterte Textformatierung mit Fett, Farben und Checkboxen.
- **EN:** Calendar view and enhanced text formatting with bold text, colors, and checkboxes.

### **v3.2 - Redundancy Update**

- **DE:** Backup- und Restore-Logik für JSON-Dateien ergänzt.
- **EN:** Added backup and restore logic for JSON files.

### **v3.3 - System Layout**

- **DE:** Toolbar optimiert; Backup- und Restore-Buttons rechtsbündig isoliert.
- **EN:** Toolbar optimization; backup and restore buttons isolated on the right.

### **v3.4 - Smart Sorting**

- **DE:** Intelligente Sortierung: Termine mit Startzeit werden vor dem Start nach START, danach nach ENDE sortiert. Die Logik gilt für `index.html` und `display.html`.
- **EN:** Intelligent sorting: appointments with start times are sorted by START before beginning and by END afterwards. Applied to `index.html` and `display.html`.

### **v3.5 - Day Segments & Overdue Tracking**

- **DE:** Ergänzt sichtbare Tages-Trenner in Monitor und E-Ink-Display. Der heutige Bereich wird besonders markiert. Überfällige Termine bleiben auf `FÄLLIG` und zeigen zusätzlich eine fortlaufende Zeit seit dem Fälligkeitszeitpunkt. Die Monats-/Resttage-Anzeige bleibt erhalten.
- **EN:** Added visible day separators in both the Monitor and E-Ink display. Today is highlighted. Overdue items remain marked as `DUE` and additionally show elapsed time since their deadline. The months/remaining-days display remains available.

### **v3.6 - Mobile Views & Urgency Tuning**

- **DE:** Neu sind `ipad.html` und `iphone.html` als read-only-Ansichten im Hochformat (Live-Uhr, Sync-Hinweis, Tages-Trenner, Überfälligkeits-Zähler, Monate/Resttage, Notizen, Checklisten; Archiv-Termine werden ausgeblendet). `index.html` kennt zusätzlich die Wiederholung „Quartalsweise“ (alle 3 Monate, mit Monatsende-Schutz). In `display.html`, `ipad.html` und `iphone.html` werden Termine ohne Startzeit erst in der letzten Stunde vor der Fälligkeit rot markiert (vorher 24 Stunden).
- **EN:** Added `ipad.html` and `iphone.html` as read-only portrait views (live clock, sync status, day separators, overdue counter, months/remaining days, notes, checklists; archived items are hidden). `index.html` also supports the new “Quarterly” recurrence (every 3 months, with month-end protection). In `display.html`, `ipad.html`, and `iphone.html`, appointments without a start time now turn red only during the last hour before their deadline (previously 24 hours).

### **v3.7 - Note Tables (Current)**

- **DE:** `ipad.html` und `iphone.html` stellen Notizzeilen mit Tabulator-getrennten Spalten (z. B. Tilgungspläne aus einer Tabelle) jetzt als echte HTML-Tabelle dar. Das behebt die unsaubere Spaltenausrichtung in Safari, die durch schriftabhängige Tabulator-Abstände entstand. Normaler Notiztext mit Fett, Farben und Checkboxen bleibt unverändert.
- **EN:** `ipad.html` and `iphone.html` now render note lines with tab-separated columns (for example amortization schedules copied from a table) as a real HTML table. This fixes the uneven column alignment in Safari caused by font-dependent tab stops. Regular note text with bold, colors, and checkboxes is unchanged.

---

## ⚙️ Einrichtung / Setup (DE/EN)

1. **GitHub:** Lege ein privates Daten-Repository an (hier `info-data`) mit `termine.json` (Inhalt `[]`) und `neu.json` (Inhalt `[]`) sowie dem Workflow `merge-neu.yml`. Die Seiten liegen im öffentlichen Repository `info-board`.
2. **Token:** Erzeuge fine-grained Tokens nur für das Daten-Repository: einen mit „Contents: Read and write“ für `index.html`, einen mit „Contents: Read-only“ für reine Anzeigegeräte. Die Tokens stehen nicht im Code. `index.html` fragt beim Login danach und speichert den Token nur lokal. Anzeigegeräte öffnen `display.html#token=…` oder `kalender.html#token=…` einmal; die Seite speichert den Token und entfernt ihn aus der Adresse.
3. **Login:** Der Login in `index.html` prüft den Token direkt bei GitHub. Es gibt keine PIN mehr.
4. **URLs:** Passe `G_URL` in `index.html` und `DATEN_API_URL` in `display.html` und `kalender.html` auf dein Daten-Repository an.
5. **Datenformat:** Jeder Termin wird in `termine.json` als Objekt im JSON-Array gespeichert. Pflichtfelder sind mindestens Titel (`name`) und Fälligkeit/Ende (`ziel`).

### Für E-Ink- und Passive-Displays

- `display.html` direkt öffnen; ein Login ist nicht erforderlich.
- Die Daten werden automatisch alle 60 Sekunden von GitHub neu geladen.
- Die Anzeige wird ebenfalls im 60-Sekunden-Raster aktualisiert.
- Die Ansicht ist absichtlich read-only und auf gute Lesbarkeit bei geringer Farbvielfalt ausgelegt.

### Für iPad und iPhone

- `ipad.html` beziehungsweise `iphone.html` im Browser öffnen oder über „Zum Home-Bildschirm“ als Web-App ablegen; ein Login ist nicht erforderlich.
- Die Daten werden alle 20 Sekunden von GitHub geladen, die Liste wird alle 15 Sekunden neu aufgebaut, die Countdowns laufen jede Sekunde.
- Die Ansichten sind read-only. Termine bearbeiten und anlegen ist nur in `index.html` möglich.
- Für Tabellen in Notizen die Spalten mit Tabulator trennen (z. B. aus einer Tabelle kopieren); die erste Zeile ohne Ziffern wird als Kopfzeile dargestellt.

---

*Orbital Control Systems v3.7 - Precision Scheduling for Mission Critical Operations.*
