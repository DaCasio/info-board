# 🛰️ Termin Monitor - Orbital Control

![Version](https://img.shields.io/badge/Version-3.8-00cae3.svg)
![Status](https://img.shields.io/badge/Status-Operational-00ff00.svg)

---

## 🇩🇪 Deutsch: Übersicht

Ein Kontrollzentrum für Termine, Fristen und Zeitfenster. `index.html` ist die Steuerzentrale zum Verwalten, `display.html` eine passive Anzeige für E-Ink-Dashboards und `kalender.html` eine responsive Kalenderansicht (Tag, Woche, Monat). Die Termindaten liegen in einem **privaten** GitHub-Repository (`info-data`); dieses öffentliche Repository enthält nur die Seiten.

### 🚀 Kernfunktionen

- **Cloud-Sync:** Speichert Daten über die GitHub REST API im privaten Daten-Repository.
- **Backup & Restore:** Lokale JSON-Snapshots erstellen und mit einem Klick wiederherstellen.
- **Duale Ansicht:** Wechsel zwischen Monitor-Liste und grafischem Kalender.
- **Intelligente Sortierung:** Vor einer Startzeit nach START, danach nach ENDE/Fälligkeit.
- **Tages-Trenner:** Termine werden nach ihrem relevanten Tag gruppiert, mit sichtbarer Datums-Trennlinie.
- **Überfälligkeits-Zähler:** Abgelaufene Termine bleiben als `FÄLLIG` markiert und zeigen die verstrichene Zeit, z. B. `ÜBERFÄLLIG SEIT 02d 05:18:00`.
- **Monate & Resttage:** Zusätzlich zum Countdown als volle Monate und Resttage.
- **Dringlichkeits-Markierung:** In `display.html` wird ein Termin ohne Startzeit erst in der letzten Stunde vor der Fälligkeit rot markiert. Fällige und überfällige Termine bleiben rot, laufende Termine mit Startzeit gelb.
- **Smart Filtering:** LIVE-Erkennung, Archiv-Funktion und dynamische Tag-Filter.
- **Rich Text & Checklisten:** Fett, Kursiv, Unterstrichen, Durchgestrichen, farbige Notizen, Checklisten sowie Aufzählungen mit Einrücken (Buttons im Editor) und Hängeeinzug bei umgebrochenen Zeilen.
- **ICS-Import:** Importiert Termine aus `.ics`-Dateien; Einträge können vorab ausgewählt werden.
- **Kalenderansicht:** `kalender.html` ist responsiv, zeigt Tages-, Wochen- und Monatsansicht und blendet Serientermine für die nächsten 365 Tage ein. Die Scrollposition bleibt bei Aktualisierungen erhalten.
- **Wiederholungslogik:** Täglich, wöchentlich mit festen Tagen, zweiwöchentlich, monatlich per Datum, monatlich per Wochentag, quartalsweise (mit Monatsende-Schutz), halbjährlich und jährlich.

### 🖥️ Seiten im Überblick

| Bereich | `index.html` | `display.html` | `kalender.html` |
|---|---|---|---|
| Zweck | Verwalten, erstellen, bearbeiten | Passive Anzeige (E-Ink) | Responsive Kalender, read-only |
| Token | Schreibtoken (Login) | Lesetoken, einmalig per URL | Lesetoken, einmalig per URL |
| Aktualisierung | Live-Countdown im Sekundentakt | Daten und Anzeige alle 60 Sekunden | Daten alle 15 Sekunden |
| Zeitangaben | Mit Sekunden | Ohne Sekunden | Ohne Sekunden |
| Tages-Trenner | Ja | Ja, für E-Ink vereinfacht | Ja |
| Rote Markierung vor Fälligkeit | Nein | Letzte Stunde | Nein |

Bei Netzwerkfehlern zeigen `display.html` und `kalender.html` weiter die zuletzt geladenen Daten.

---

## 🇺🇸 English: Overview

A control center for appointments, deadlines, and time windows. `index.html` is the control center for managing items, `display.html` is a passive E-Ink dashboard view, and `kalender.html` is a responsive calendar (day, week, month). Appointment data lives in a **private** GitHub repository (`info-data`); this public repository only contains the pages.

### 🚀 Key Features

- **Cloud Sync:** Persists data to the private data repository through the GitHub REST API.
- **Backup & Restore:** Create local JSON snapshots and restore them with one click.
- **Dual Interface:** Toggle between the Monitor List and a graphical Calendar.
- **Intelligent Sorting:** START before an item begins, END/deadline afterwards.
- **Day Separators:** Groups appointments by day with a clear date separator.
- **Overdue Counter:** Expired items stay marked `DUE` and show elapsed time, e.g. `OVERDUE FOR 02d 05:18:00`.
- **Months & Remaining Days:** Shown alongside the countdown.
- **Urgency Highlight:** In `display.html`, an item without a start time turns red only in the last hour before its deadline. Due and overdue items stay red; running items with a start time stay yellow.
- **Smart Filtering:** LIVE detection, archiving, and dynamic tag filters.
- **Rich Text & Checklists:** Bold, italic, underline, strikethrough, colored notes, checklists, and bullet lists with indent buttons and hanging indents for wrapped lines.
- **ICS Import:** Imports appointments from `.ics` files with pre-import selection.
- **Calendar View:** `kalender.html` is responsive, offers day, week, and month views, and expands recurring items for the next 365 days. Scroll position is kept across updates.
- **Recurrence Logic:** Daily, weekly with fixed weekdays, biweekly, monthly by date, monthly by weekday, quarterly (with month-end protection), half-yearly, and yearly.

---

## 📁 Dateistruktur / File Structure

```text
info-board (öffentlich / public)
├── index.html       # Steuerzentrale: Editor + Monitor + Kalender; Schreibtoken
├── display.html     # Passive E-Ink-/Dashboard-Anzeige; Lesetoken
├── kalender.html    # Responsive Kalenderansicht; Lesetoken
└── README.md        # Diese Dokumentation

info-data (privat / private)
├── termine.json     # Datenbank: JSON-Array mit allen Terminen
├── neu.json         # Eingang für neue Termine
└── .github/workflows/merge-neu.yml  # Übernimmt neu.json in termine.json
```

---

## 📜 Versions-Historie / Version History

### **v1.0 - The Core**

- **DE:** Grundlegendes Listing, lokale Speicherung, einfaches Design.
- **EN:** Basic listing, local storage, simple design.

### **v2.0 - Orbital Sync**

- **DE:** GitHub-API-Anbindung für Cloud-Sync, PIN-Login.
- **EN:** GitHub API cloud synchronization and PIN login.

### **v3.0 - Tactical UI**

- **DE:** „Orbital“-Dark-Design, Countdown-Timer und Tag-System.
- **EN:** Orbital dark design, countdown timers, and tag system.

### **v3.1 - Calendar & Rich Text**

- **DE:** Kalenderansicht und erweiterte Textformatierung.
- **EN:** Calendar view and enhanced text formatting.

### **v3.2 - Redundancy Update**

- **DE:** Backup- und Restore-Logik für JSON-Dateien.
- **EN:** Backup and restore logic for JSON files.

### **v3.3 - System Layout**

- **DE:** Toolbar optimiert; Backup- und Restore-Buttons rechtsbündig.
- **EN:** Toolbar optimization; backup and restore buttons on the right.

### **v3.4 - Smart Sorting**

- **DE:** Sortierung nach START vor dem Beginn, danach nach ENDE.
- **EN:** Sorted by START before beginning and by END afterwards.

### **v3.5 - Day Segments & Overdue Tracking**

- **DE:** Tages-Trenner, markierter heutiger Bereich, Überfälligkeits-Zähler.
- **EN:** Day separators, highlighted today, overdue counter.

### **v3.6 - Urgency Tuning**

- **DE:** Quartalsweise Wiederholung; rote Markierung ohne Startzeit erst in der letzten Stunde (vorher 24 Stunden).
- **EN:** Quarterly recurrence; red highlight without start time only in the last hour (previously 24 hours).

### **v3.7 - Calendar & Notes**

- **DE:** Gemeinsame responsive `kalender.html`, 365-Tage-Vorschau für Serien, 15-Sekunden-Updates, Einrück-/Aufzählungsbuttons und Hängeeinzug in Notizen.
- **EN:** Shared responsive `kalender.html`, 365-day preview for recurring items, 15-second updates, indent/bullet buttons and hanging indents in notes.

### **v3.8 - Private Data (Current)**

- **DE:** Termindaten, `neu.json` und der Merge-Workflow wurden in das private Repository `info-data` verschoben. Zugriff über fine-grained Tokens: Schreibtoken für `index.html`, Lesetoken für Anzeigen. Die Tokens stehen nicht im Code. Die Seiten `ipad.html` und `iphone.html` entfallen; `kalender.html` ersetzt sie.
- **EN:** Appointment data, `neu.json`, and the merge workflow moved to the private repository `info-data`. Access uses fine-grained tokens: a write token for `index.html`, a read token for displays. Tokens are not in the code. `ipad.html` and `iphone.html` were removed; `kalender.html` replaces them.

---

## ⚙️ Einrichtung / Setup (DE/EN)

1. **GitHub:** Lege ein privates Daten-Repository an (hier `info-data`) mit `termine.json` (Inhalt `[]`), `neu.json` (Inhalt `[]`) und dem Workflow `merge-neu.yml`. Die Seiten liegen im öffentlichen Repository `info-board`.
2. **Token:** Erzeuge fine-grained Tokens nur für das Daten-Repository: einen mit „Contents: Read and write“ für `index.html`, einen mit „Contents: Read-only“ für reine Anzeigegeräte. `index.html` fragt beim Login nach dem Schreibtoken und speichert ihn nur lokal.
3. **Anzeigegeräte:** Öffne `display.html#token=LESETOKEN` bzw. `kalender.html#token=LESETOKEN` einmal. Die Seite speichert den Token lokal und entfernt ihn aus der Adresszeile. Geräte, auf denen auch `index.html` genutzt wird, teilen den lokalen Speicher.
4. **URLs:** Passe `G_URL` in `index.html` und `DATEN_API_URL` in `display.html` und `kalender.html` auf dein Daten-Repository an.
5. **Datenformat:** Jeder Termin ist ein Objekt im JSON-Array von `termine.json`. Pflichtfelder sind mindestens Titel (`name`) und Fälligkeit/Ende (`ziel`).
6. **Neue Termine:** Eintrag in `neu.json` des Daten-Repositorys; der Workflow übernimmt ihn in `termine.json`.

### Für E-Ink- und Passive-Displays

- `display.html` mit Lesetoken einmal öffnen (siehe oben).
- Daten und Anzeige werden alle 60 Sekunden aktualisiert.
- Die Ansicht ist read-only und auf gute Lesbarkeit bei geringer Farbvielfalt ausgelegt.

---

*Orbital Control Systems v3.8 - Precision Scheduling for Mission Critical Operations.*
