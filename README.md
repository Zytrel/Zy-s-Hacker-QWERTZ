# Zy's Hacker QWERTZ

Tastaturlayout (de-DE) für Windows, Mit Mathe/Griechisch und was man so an und ab mal braucht. ;)  
Caps-Lock wird endlich mal sinnvoll, und toggled nur die Zahlenreihe.

![Belegung](docs/Belegung.png)

Die Übersicht gibt es auch als [SVG](docs/Belegung.svg).

## Inhalt

| Pfad | Beschreibung |
| --- | --- |
| `layout/Zy's Hacker QWERTZ.klc` | Layoutdatei für MSKLC (UTF-16, CRLF) |
| `docs/Belegung.png`, `docs/Belegung.svg` | Übersicht der Belegung, aus der `.klc` erzeugt |
| `tools/make_layout_overview.py` | Skript, das die Übersicht aus der `.klc` erzeugt |

## Eigenschaften

- Name: `Hacker QWERTZ` (KBD `ger-zy`), Version 1.0, Locale `de-DE`
- Ebenen: normal, Shift, Strg, AltGr und AltGr+Shift

## Installation

1. [Microsoft Keyboard Layout Creator](https://www.microsoft.com/en-us/download/details.aspx?id=102134) installieren.
2. `layout/Zy's Hacker QWERTZ.klc` über *File → Load Source File* öffnen.
3. *Project → Build DLL and Setup Package* wählen und das erzeugte `setup.exe` ausführen.

Die kompilierten DLLs und MSIs sind nicht im Repository enthalten.

## Übersicht neu erzeugen

```
python3 tools/make_layout_overview.py "layout/Zy's Hacker QWERTZ.klc" docs/Belegung.svg
```

Das Skript schreibt ein SVG. Die PNG-Datei wird daraus separat gerendert.
