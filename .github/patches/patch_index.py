import sys

PFAD = "index.html"
s = open(PFAD, encoding="utf-8", newline="").read()

if "indentSelection" in s:
    print("index.html ist bereits gepatcht")
    sys.exit(0)

anker_btn = '<button class="tool-btn" onclick="addChecklistItem()">+ CHECKBOX</button>'
if s.count(anker_btn) != 1:
    sys.exit("Anker fuer die Buttons nicht eindeutig gefunden")

zeilenende = "\r\n" if "\r\n" in s else "\n"
neue_buttons = [
    anker_btn,
    '<button class="tool-btn" onclick="indentSelection(-1)" title="Ausruecken (Shift+Tab)">\u2190 AUSR\u00dcCKEN</button>',
    '<button class="tool-btn" onclick="indentSelection(1)" title="Einruecken (Tab)">\u2192 EINR\u00dcCKEN</button>',
    '<button class="tool-btn" onclick="listSelection(\'bullet\')" title="Aufz\u00e4hlung mit Punkten">\u2022 PUNKTE</button>',
    '<button class="tool-btn" onclick="listSelection(\'number\')" title="Aufz\u00e4hlung mit Nummern">1. NUMMERN</button>',
]
s = s.replace(anker_btn, (zeilenende + "                ").join(neue_buttons))

JS = r"""
    /* ---- Einruecken und Listen fuer das Notizfeld ---- */
    const NOTIZ_EINZUG = '    ';

    function notizZeilenBereich(area) {
        const v = area.value;
        const s = area.selectionStart;
        let e = area.selectionEnd;
        if (e > s && v.charAt(e - 1) === '\n') e--;
        const start = s === 0 ? 0 : v.lastIndexOf('\n', s - 1) + 1;
        let end = v.indexOf('\n', e);
        if (end === -1) end = v.length;
        return { start: start, end: end };
    }

    function notizZeilenAendern(fn) {
        const area = document.getElementById('t-note');
        const v = area.value;
        const r = notizZeilenBereich(area);
        const out = fn(v.substring(r.start, r.end).split('\n')).join('\n');
        area.value = v.substring(0, r.start) + out + v.substring(r.end);
        area.focus();
        area.setSelectionRange(r.start, r.start + out.length);
    }

    function indentSelection(richtung) {
        notizZeilenAendern(lines => lines.map(l => {
            if (richtung > 0) return l.length ? NOTIZ_EINZUG + l : l;
            return l.replace(/^( {1,4}|\t)/, '');
        }));
    }

    function listSelection(art) {
        notizZeilenAendern(lines => {
            const gefuellt = lines.filter(l => l.trim().length);
            const schonListe = gefuellt.length > 0 && gefuellt.every(l =>
                art === 'bullet' ? /^\s*\u2022 /.test(l) : /^\s*\d+\. /.test(l));
            const zaehler = {};
            return lines.map(l => {
                if (!l.trim().length) return l;
                const m = l.match(/^(\s*)([\s\S]*)$/);
                const einzug = m[1];
                const rest = m[2].replace(/^(\u2022 |\d+\. )/, '');
                if (schonListe) return einzug + rest;
                if (art === 'bullet') return einzug + '\u2022 ' + rest;
                zaehler[einzug.length] = (zaehler[einzug.length] || 0) + 1;
                return einzug + zaehler[einzug.length] + '. ' + rest;
            });
        });
    }

    document.getElementById('t-note').addEventListener('keydown', ev => {
        if (ev.key === 'Tab') {
            ev.preventDefault();
            indentSelection(ev.shiftKey ? -1 : 1);
        }
    });
"""
JS = JS.replace("\n", zeilenende)

ende = s.rfind("</script>")
if ende == -1:
    sys.exit("Kein </script> gefunden")
s = s[:ende] + JS.lstrip("\r\n") + zeilenende + s[ende:]

open(PFAD, "w", encoding="utf-8", newline="").write(s)
print("index.html gepatcht")
