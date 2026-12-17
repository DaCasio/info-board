import re, sys

HELPER = r"""
    /* ---- Notizzeilen mit Einzug und Haenge-Einzug (Listen) ---- */
    function notizZeileMitEinzug(zeile, formatFn) {
        const m = zeile.match(/^( *)(\u2022 |\d+\. )?([\s\S]*)$/);
        const n = m[1].length;
        const marker = m[2] ? m[2].trim() : '';
        if (!n && !marker) {
            return '<div>' + (zeile.trim() ? formatFn(zeile) : '&nbsp;') + '</div>';
        }
        const inhalt = m[3].trim() ? formatFn(m[3]) : '&nbsp;';
        const einzug = n * 0.5;
        if (!marker) return '<div style="padding-left:' + einzug + 'em">' + inhalt + '</div>';
        return '<div style="padding-left:' + (einzug + 1.6) + 'em;text-indent:-1.6em">' +
            '<span style="display:inline-block;min-width:1.6em;text-indent:0">' + marker + '</span>' +
            inhalt + '</div>';
    }
"""

DATEIEN = {
    'index.html': (r"""function format\s*\(txt\)\s*\{""", 'function formatRoh(txt) {', r"""
    function format(txt) {
        if (!txt) return '';
        return txt.split(/\r?\n/).map(z => notizZeileMitEinzug(z, formatRoh)).join('');
    }
"""),
    'display.html': (r"""function formatNotiz\s*\(txt\)\s*\{""", 'function formatNotizRoh(txt) {', r"""
        function formatNotiz(txt) {
            if (!txt) return '';
            return txt.split(/\r?\n/).map(z => notizZeileMitEinzug(z, formatNotizRoh)).join('');
        }
"""),
    'kalender.html': (r"""function formatNotizText\s*\(txt\)\s*\{""", 'function formatNotizTextRoh(txt) {', r"""
        function formatNotizText(txt) {
            return txt.split(/\r?\n/).map(z => notizZeileMitEinzug(z, formatNotizTextRoh)).join('');
        }
"""),
}

for pfad, (muster, neu_kopf, wrapper) in DATEIEN.items():
    s = open(pfad, encoding="utf-8", newline="").read()
    if "notizZeileMitEinzug" in s:
        print(pfad + ": bereits gepatcht")
        continue
    treffer = re.findall(muster, s)
    if len(treffer) != 1:
        sys.exit(pfad + ": Funktion nicht eindeutig gefunden (" + str(len(treffer)) + ")")
    zeilenende = "\r\n" if "\r\n" in s else "\n"
    s = re.sub(muster, lambda _m: neu_kopf, s, count=1)
    block = (HELPER + wrapper).replace("\n", zeilenende).lstrip("\r\n")
    ende = s.rfind("</script>")
    if ende == -1:
        sys.exit(pfad + ": kein </script> gefunden")
    s = s[:ende] + block + zeilenende + s[ende:]
    open(pfad, "w", encoding="utf-8", newline="").write(s)
    print(pfad + ": gepatcht")
