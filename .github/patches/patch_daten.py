import re, sys

def lies(pfad):
    return open(pfad, encoding="utf-8", newline="").read()

def schreibe(pfad, text):
    open(pfad, "w", encoding="utf-8", newline="").write(text)

def ersetze(s, muster, ersatz, name, flags=0):
    s2, n = re.subn(muster, lambda _m: ersatz, s, count=0, flags=flags)
    if n != 1:
        sys.exit(name + ": " + str(n) + " Treffer, erwartet 1")
    return s2

def mit_zeilenende(text, s):
    return text.replace("\n", "\r\n" if "\r\n" in s else "\n")

ergebnis = {}

DATEN_ALT = r"const DATEN_URL = 'termine\.json';.*?async function ladeTermineText\(\) \{.*?\n        \}\n"
HOLE = r"async function holeDaten\(\) \{.*?\n        \}\n"

DATEN_NEU = r"""const DATEN_API_URL = 'https://api.github.com/repos/DaCasio/info-data/contents/termine.json';
        const TOKEN_SCHLUESSEL = 'termin_monitor_lesetoken';

        (function tokenAusAdresse() {
            const m = location.hash.match(/token=([^&]+)/);
            if (!m) return;
            localStorage.setItem(TOKEN_SCHLUESSEL, decodeURIComponent(m[1]));
            history.replaceState(null, '', location.pathname + location.search);
        })();

        function holeToken() {
            return localStorage.getItem('termin_monitor_token') || localStorage.getItem(TOKEN_SCHLUESSEL) || '';
        }

        async function ladeTermineText() {
            const token = holeToken();
            if (!token) throw new Error('Kein Zugang: Seite einmal mit #token=DEIN_LESETOKEN \u00f6ffnen oder in der Steuerzentrale anmelden.');
            const r = await fetch(DATEN_API_URL, {
                headers: { 'Authorization': 'token ' + token, 'Accept': 'application/vnd.github.raw+json' },
                cache: 'no-store'
            });
            if (r.status === 401) {
                localStorage.removeItem(TOKEN_SCHLUESSEL);
                localStorage.removeItem('termin_monitor_token');
                throw new Error('Token ung\u00fcltig oder abgelaufen (HTTP 401).');
            }
            if (r.status === 404) throw new Error('Kein Zugriff auf info-data (HTTP 404). Token pr\u00fcfen.');
            if (!r.ok) throw new Error('HTTP ' + r.status);
            return await r.text();
        }
"""

HOLE_DISPLAY = r"""async function holeDaten() {
            try {
                termineDaten = JSON.parse(await ladeTermineText());
                updateAnzeige();
            } catch (e) {
                if (!termineDaten.length) {
                    document.getElementById('liste').innerHTML = 'Fehler beim Laden der Daten: ' + e.message;
                }
            }
        }
"""

HOLE_KALENDER = r"""async function holeDaten() {
            try {
                const text = await ladeTermineText();
                setSync('Sync ' + new Date().toLocaleTimeString('de-DE'), false);
                if (text !== datenJson) {
                    datenJson = text;
                    termineDaten = JSON.parse(text);
                    neuZeichnen();
                }
            } catch (e) {
                setSync('Sync-Fehler \u2013 ' + e.message, true);
                if (!datenJson) {
                    document.getElementById('kalender').innerHTML = '<p class="leer">' + esc(e.message) + '</p>';
                }
            }
        }
"""

# ---------------- index.html ----------------
s = lies("index.html")
if "repos/dacasio/info-data" in s.lower():
    print("index.html: bereits umgestellt")
else:
    s = ersetze(s, r"(const G_URL\s*=\s*'https://api\.github\.com/repos/)dacasio/info-board(/contents/termine\.json')",
                "const G_URL = 'https://api.github.com/repos/dacasio/info-data/contents/termine.json'", "index G_URL", flags=re.I)
    s = s.replace("Fine-grained GitHub-Token (Contents: Read and write)", "Fine-grained GitHub-Token f\u00fcr info-data (Contents: Read and write)")
    ergebnis["index.html"] = s

# ---------------- display.html / kalender.html ----------------
for pfad, hole_neu in (("display.html", HOLE_DISPLAY), ("kalender.html", HOLE_KALENDER)):
    s = lies(pfad)
    if "DATEN_API_URL" in s:
        print(pfad + ": bereits umgestellt")
        continue
    s = ersetze(s, DATEN_ALT, mit_zeilenende(DATEN_NEU, s), pfad + " Datenabruf", flags=re.S)
    s = ersetze(s, HOLE, mit_zeilenende(hole_neu, s), pfad + " holeDaten", flags=re.S)
    ergebnis[pfad] = s

# ---------------- README.md (nicht kritisch) ----------------
try:
    r = lies("README.md")
    if "info-data" not in r:
        r = re.sub(r'(?m)^1\. \*\*GitHub:\*\*.*$', lambda _m: "1. **GitHub:** Lege ein privates Daten-Repository an (hier `info-data`) mit `termine.json` (Inhalt `[]`) und `neu.json` (Inhalt `[]`) sowie dem Workflow `merge-neu.yml`. Die Seiten liegen im \u00f6ffentlichen Repository `info-board`.", r)
        r = re.sub(r'(?m)^2\. \*\*Token:\*\*.*$', lambda _m: "2. **Token:** Erzeuge fine-grained Tokens nur f\u00fcr das Daten-Repository: einen mit \u201eContents: Read and write\u201c f\u00fcr `index.html`, einen mit \u201eContents: Read-only\u201c f\u00fcr reine Anzeigeger\u00e4te. Die Tokens stehen nicht im Code. `index.html` fragt beim Login danach und speichert den Token nur lokal. Anzeigeger\u00e4te \u00f6ffnen `display.html#token=\u2026` oder `kalender.html#token=\u2026` einmal; die Seite speichert den Token und entfernt ihn aus der Adresse.", r)
        r = re.sub(r'(?m)^4\. \*\*URLs:\*\*.*$', lambda _m: "4. **URLs:** Passe `G_URL` in `index.html` und `DATEN_API_URL` in `display.html` und `kalender.html` auf dein Daten-Repository an.", r)
        ergebnis["README.md"] = r
except FileNotFoundError:
    pass

for pfad, text in ergebnis.items():
    schreibe(pfad, text)
    print(pfad + ": ge\u00e4ndert")
