import re, sys

def lies(pfad):
    return open(pfad, encoding="utf-8", newline="").read()

def schreibe(pfad, text):
    open(pfad, "w", encoding="utf-8", newline="").write(text)

def ersetze(s, muster, ersatz, name, erwartet=1, flags=0):
    s2, n = re.subn(muster, lambda _m: ersatz, s, flags=flags)
    if n != erwartet:
        sys.exit(name + ": " + str(n) + " Treffer, erwartet " + str(erwartet))
    return s2

def vor_letztem_script_ende(s, block, name):
    ende = s.rfind("</script>")
    if ende == -1:
        sys.exit(name + ": kein </script> gefunden")
    zl = "\r\n" if "\r\n" in s else "\n"
    return s[:ende] + block.replace("\n", zl).lstrip("\r\n") + zl + s[ende:]

ergebnis = {}

# ---------------- index.html ----------------
s = lies("index.html")
if "termin_monitor_token" in s:
    print("index.html: bereits gepatcht")
else:
    s = ersetze(s, r'const t1\s*=\s*"[^"]*";\s*const t2\s*=\s*"[^"]*";',
                "let GH_TOKEN = localStorage.getItem('termin_monitor_token') || '';", "index Token-Konstanten")
    s, n = re.subn(r't1\s*\+\s*t2', lambda _m: "GH_TOKEN", s)
    if n < 1:
        sys.exit("index.html: keine Token-Verwendung gefunden")
    s = ersetze(s, r'\n[ \t]*const P_ENC\s*=\s*"[^"]*";', "", "index PIN-Konstante")
    s = s.replace('placeholder="PIN" style="width:140px;', 'placeholder="GitHub-Token einf\u00fcgen" autocomplete="off" style="width:min(80vw,380px);')
    s = s.replace('font-size:24px; border: 2px solid var(--accent);">', 'font-size:16px; border: 2px solid var(--accent);">')
    s = s.replace('<h2 style="color:var(--accent); margin-top:0;">SYSTEM LOGIN</h2>', '<h2 style="color:var(--accent); margin-top:0;">SYSTEM LOGIN</h2><div style="color:#aaa; font-size:0.8em; margin-bottom:10px;">Fine-grained GitHub-Token (Contents: Read and write)</div>')
    block = r"""
    /* ---- Login per GitHub-Token statt PIN ---- */
    async function login(auto = false) {
        const feld = document.getElementById('pin');
        const token = auto ? GH_TOKEN : (feld.value || '').trim();
        if (!token) return;
        try {
            const res = await fetch(G_URL, { headers: { 'Authorization': 'token ' + token }, cache: 'no-store' });
            if (res.status === 401 || res.status === 403 || res.status === 404) {
                if (auto) { localStorage.removeItem('termin_monitor_token'); GH_TOKEN = ''; }
                else alert('Token ung\u00fcltig oder ohne Zugriff auf das Repository (HTTP ' + res.status + ').');
                return;
            }
        } catch (e) {
            if (!auto) { alert('Keine Verbindung zu GitHub.'); return; }
        }
        GH_TOKEN = token;
        localStorage.setItem('termin_monitor_token', token);
        localStorage.removeItem('termin_monitor_auth');
        feld.value = '';
        document.getElementById('login-overlay').style.display = 'none';
        document.getElementById('main-content').style.display = 'block';
        isLogged = true;
        load();
    }

    function logout() {
        localStorage.removeItem('termin_monitor_token');
        localStorage.removeItem('termin_monitor_auth');
        location.reload();
    }

    window.onload = () => { if (GH_TOKEN) login(true); };
    document.getElementById('pin').addEventListener('keydown', ev => { if (ev.key === 'Enter') login(); });
"""
    s = vor_letztem_script_ende(s, block, "index.html")
    if "github_pat_" in s:
        sys.exit("index.html: Token steht noch im Code")
    ergebnis["index.html"] = s

DATEN = r"""
        const DATEN_URL = 'termine.json';
        const DATEN_FALLBACK_URL = 'https://raw.githubusercontent.com/DaCasio/info-board/main/termine.json';

        async function ladeTermineText() {
            const bust = '?t=' + Date.now();
            try {
                const r = await fetch(DATEN_URL + bust, { cache: 'no-store' });
                if (r.ok) return await r.text();
            } catch (e) { }
            const r2 = await fetch(DATEN_FALLBACK_URL + bust, { cache: 'no-store' });
            if (!r2.ok) throw new Error('HTTP ' + r2.status);
            return await r2.text();
        }
"""

def token_entfernen(s, name):
    s = ersetze(s, r'\n[ \t]*const t1\s*=\s*"[^"]*";', "", name + " t1")
    s = ersetze(s, r'\n[ \t]*const t2\s*=\s*"[^"]*";', "", name + " t2")
    s = ersetze(s, r'\n[ \t]*const GITHUB_TOKEN\s*=\s*t1\s*\+\s*t2;', "", name + " GITHUB_TOKEN")
    s = ersetze(s, r"\n[ \t]*const GITHUB_URL\s*=\s*'[^']*';", "", name + " GITHUB_URL")
    return s

HOLE = r"async function holeDaten\(\) \{.*?\n        \}\n"

# ---------------- display.html ----------------
s = lies("display.html")
if "DATEN_FALLBACK_URL" in s:
    print("display.html: bereits gepatcht")
else:
    s = token_entfernen(s, "display.html")
    neu = DATEN.lstrip("\n") + r"""
        async function holeDaten() {
            try {
                termineDaten = JSON.parse(await ladeTermineText());
                updateAnzeige();
            } catch (e) {
                document.getElementById('liste').innerHTML = 'Fehler beim Laden der Daten.';
            }
        }
"""
    s = ersetze(s, HOLE, neu.replace("\n", "\r\n" if "\r\n" in s else "\n"), "display.html holeDaten", flags=re.S)
    if "github_pat_" in s:
        sys.exit("display.html: Token steht noch im Code")
    ergebnis["display.html"] = s

# ---------------- kalender.html ----------------
s = lies("kalender.html")
if "DATEN_FALLBACK_URL" in s:
    print("kalender.html: bereits gepatcht")
else:
    s = token_entfernen(s, "kalender.html")
    neu = DATEN.lstrip("\n") + r"""
        async function holeDaten() {
            try {
                const text = await ladeTermineText();
                setSync('Sync ' + new Date().toLocaleTimeString('de-DE'), false);
                if (text !== datenJson) {
                    datenJson = text;
                    termineDaten = JSON.parse(text);
                    neuZeichnen();
                }
            } catch (e) {
                setSync('Offline \u2013 letzte Daten', true);
            }
        }
"""
    s = ersetze(s, HOLE, neu.replace("\n", "\r\n" if "\r\n" in s else "\n"), "kalender.html holeDaten", flags=re.S)
    if "github_pat_" in s:
        sys.exit("kalender.html: Token steht noch im Code")
    ergebnis["kalender.html"] = s

# ---------------- README.md (nicht kritisch) ----------------
try:
    r = lies("README.md")
    if "fine-grained" not in r:
        r = re.sub(r'(?m)^2\. \*\*Token:\*\*.*$', lambda _m: "2. **Token:** Erzeuge einen fine-grained GitHub Personal Access Token nur f\u00fcr dieses Repository mit der Berechtigung \u201eContents: Read and write\u201c. Der Token steht nicht im Code: `index.html` fragt ihn beim ersten \u00d6ffnen ab und speichert ihn nur lokal im Browser. `display.html` und `kalender.html` brauchen keinen Token, sie lesen `termine.json` direkt.", r)
        r = re.sub(r'(?m)^3\. \*\*PIN:\*\*.*$', lambda _m: "3. **Login:** Der Login in `index.html` pr\u00fcft den Token direkt bei GitHub. Es gibt keine PIN mehr.", r)
        r = re.sub(r'(?m)^4\. \*\*URLs:\*\*.*$', lambda _m: "4. **URLs:** Passe `G_URL` in `index.html` und `DATEN_FALLBACK_URL` in `display.html` und `kalender.html` auf dein Repository an.", r)
        r = r.replace("PIN-Login erforderlich", "Token-Login erforderlich")
        ergebnis["README.md"] = r
except FileNotFoundError:
    pass

for pfad, text in ergebnis.items():
    schreibe(pfad, text)
    print(pfad + ": gepatcht")
