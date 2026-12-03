# Börsenlehre – Regeln für Videos

Diese Regeln gelten für jedes Video, das für den Kanal „Börsenlehre“ erstellt wird.
**Aktueller Stil: v4** – nachgebaut nach dem „finanzlehre“-Screen-Recording vom 22.11.2026 (Frame-für-Frame analysiert).

## Immer mitliefern
- **Video in 60 fps** (nicht 120), Hochformat 1080×1920.
- **Cover** (1080×1920, JPG + PNG) im Stil der Vorlage-Cover (`video-tools/v4/make_cover.py`, Konfig `cover` in compose4.json):
  weißer Hintergrund, oben links Rubrik mit Farbbalken (BÖRSENNEWS = grün, SPEZIALAUSGABE = rot, ERKLÄRT = grau),
  große Anton-Headline in gemischter Schreibweise (eine Zeile in Rubrikfarbe), darunter Pastell-Feld
  (grün/rosa/lavendel) mit Pinguin-Brustbild. Keine Emojis, kein Badge. Wichtiges im 3:4-Ausschnitt (y 240–1680).
  Dem Nutzer als Datei (Anhang) schicken, nicht nur als Vorschau.
- Caption-Vorschlag mit Hashtags und „Keine Anlageberatung.“
- Quellen für alle Zahlen.

## Video-Stil v4 (`video-tools/v4/`: scene3d.html → render3d.js → compose4.py → mix4.py)
- Cremefarbene **Kopfleiste** oben: Pinguin-Avatar · „börsenlehre“ · THEMA (fett) + Datum (grau). Keine Fortschrittsleiste, kein gelbes Badge.
- **Durchgehende 3D-Stadt** (lavendel-weiße „Ton“-Optik, Nebel, weiche Schatten): Straße mit Börsen- und Bürogebäuden,
  Rotunden, Laternen, Ampeln, Bäumen. Jede Szene ist eine **Station** entlang der Straße (`stations`); die Kamera fährt
  fließend dorthin (Bogen + leichter Schwenk, `cams` in seg.json), dazwischen langsamer Dolly. Objekte stehen fest in der
  Welt und wachsen beim Ankommen heraus (kein Auf-/Zuploppen). Szenen-Bausteine: Münzstapel + %, Angelhaken + ?,
  Zahnräder, GEWINN-Sockel mit Chartlinie gegen roten DECKEL (Buchstaben kippen nacheinander), wachsende
  Vergleichssäulen, Pokal + Pfeil, Münzregen.
- **Filter am Anfang** (`filter` in compose4.json): weicher Rosa-Lila-Verlauf + leichte Unschärfe über dem Hintergrund,
  blendet beim ersten Kamerawechsel aus. Bei Close-ups Tiefenunschärfe im Hintergrund (`dof_blur`).
- **Aus Vorlage 2 („Rechenzentren im All“):** Titel-Banner oben (cremefarbener Kasten, 2 Zeilen Anton, ein Wort gold;
  `banner`), **keine** schwebenden Bokeh-Partikel/„Blasen“ mehr (`particles` weglassen – Wunsch vom 24.11.), Orbit-Kamera um ein Held-Objekt
  (`cams` mit `orbit`/`a0`/`z`), Pinguin verlässt das Bild nach unten für reine 3D-Passagen (`shots` mit `[t, 560, 2700]`)
  und kommt zur Pointe im Close-up zurück, kleine Pille oben (`toppills`), Maßlinie mit Beschriftung (`dimlines`),
  Glas-Etikett mit Zeigerlinie (`labels`). Weitere 3D-Bausteine: Kalender-Held, rote Kerzen, Fabrik mit Flaggen + Rauch,
  aufgehende Sonne, Server-Rack mit LEDs + 3D-Logotext, Wochen-Kacheln MO–FR. Pro Video nur die nötigen Objekte (`use`).
  **Flug ins Gebäude** (Vorlage 24.11.): Station `dc` = KI-Rechenzentrum mit Tor; Kamera-Keyframes mit `lz` (Blickziel z),
  `move`/`lead` pro Keyframe fliegen durchs Tor in die Serverhalle; dazu weicher Weißblitz `flashes: [[t, dauer, stärke]]`.
- Projekt-Konfigurationen liegen in `video-tools/v4/projects/<name>/` (compose4.json, seg.json, words.json).
- **Headlines**: große dunkle Anton-Schrift, 1–2 Zeilen (2. Zeile optional rot), Pop-in mit Überschwingen, raus nach oben.
- **Großer Pinguin** mit weichen Kamerafahrten: `full` ↔ `mid` ↔ `close` (Close-up bei Pointen), 4 Posen
  (base/q/shock/explain) mit Mundbewegung, kleiner Hüpfer beim Posenwechsel.
- **Gelbes Einzelwort** über dem Kopf (schwarze Kontur), bei Betonung drei Striche darüber (`marks`).
- **Milchglas-Karten** (Inter): Titel + Tag rechts, graue Unterzeile, Zeilen „Label … Wert“ mit hochzählendem Wert,
  optional durchgestrichener Altwert, graue Fußzeile mit Stand/Quelle. Sticker-Emoji kann kurz in der Karte erscheinen.
- Große grüne/rote Prozentzahl mit grauer Unterzeile („STAND …“) für Kursbewegungen (`counts`).
- Sticker-Emojis (Twemoji) neben dem Pinguin, wackeln leicht. Soundeffekte und Musik leise (music_lufs −33, sfx_gain 0.45).
- Untertitel nicht einbrennen (nur das gelbe Einzelwort).

## Tools
- **ElevenLabs nur für Audio**: Stimme, Wort-Timings, Soundeffekte, Musik. Keine Bilder/Videos damit.
- Stimme: voice_id `nsFsExJHz4xV1sOX6Kdn` (Christian Plasa – Social Media), Modell `eleven_v4`, 1 Take.
- **Tempo** (Wunsch 29.11.): Stimme zügig – `[excited, fast-paced]`-Tag und `atempo=1.15` (statt 1.06); Wort-Timings durch 1.15 teilen.
- **Musik** (Wunsch 29.11.): spannende Instrumental-Musik (ElevenLabs Music, `music` in compose4.json), aber **leise** im Hintergrund (music_lufs −33, nie lauter als die Stimme).
- Pinguin-Originale: `pinguin/mundbewegung/` (4 Posen × Mund zu/halb/offen). Frische Session: `bash video-tools/v4/setup.sh`.

## Inhalt
- Fakten vorher recherchieren, Zwischenstände als „Zwischenstand“ kennzeichnen.
- Bei Anthropic-Themen neutral bleiben (Claude ist von Anthropic).
- Keine politische Symbolik (z. B. keine Länderflaggen an der Fabrik: `flagsT: [1e9,1e9,1e9]`).
- Bei Personen-/Rechtsthemen vorsichtig formulieren („laut Berichten“, „mutmaßlich“, klar sagen, wenn niemand angeklagt ist).

## Werbung / Empfehlungslinks
- Werbevideos klar als **WERBUNG** kennzeichnen (Kopfleiste `topic: "WERBUNG"`, Cover-Rubrik `WERBUNG` = grün).
- Offenlegen, was der Nutzer davon hat (z. B. Trade Republic: 5 % Zinsen für 2 Monate). Keine Bonusbeträge erfinden.
- Hinweis „Investieren birgt Risiken“ + „Keine Anlageberatung“.

## Caption
- **Kurz halten** (Wunsch 30.11.): 2–4 Zeilen, dann Hashtags, dann „Keine Anlageberatung.“ + Quellen.

## Ablauf & Erfahrungswerte (Stand 03.12.)
- Nutzer will Videos **schnell**, um sie am selben Tag zu posten. Bei „Video idee“: 2–3 aktuelle Ideen recherchieren, eine empfehlen.
- Stimme: `creative_generate_speech` → warten bis fertig → erst dann `creative_transcribe_audio` mit `connect_from` = Sprach-Node
  (zu frühes Transkribieren hat einmal die Sprache neu generiert). Wort-Timings ÷ 1.15, Wörter in `[...]`/mit `]` am Ende entfernen,
  dann `ffmpeg -af atempo=1.15 -ar 48000 -ac 1 voice.wav`.
- Konfig per Python-Skript erzeugen: vorheriges `projects/<x>/compose4.json` laden und `c.update({...})`; Kopie nach `projects/<name>/`.
- Render: `node render3d.js bg3d.mp4 <dur> 60 && python3 compose4.py comp.mp4 && python3 mix4.py comp.mp4 <name>_60fps.mp4` (~20–25 min).
  Testframes: `node render3d.js test 0 0 <t…>` + `python3 compose4.py test <t…>`.
- **Nie zwei Renders gleichzeitig** (gemeinsame Dateien bg3d.mp4, comp.mp4, compose4.json, voice.wav, words.json).
- Stationen ca. 18 auseinander; vor manchen steht eine Ampel → Versatz (z. B. cmp bei 57/93) vermeidet Verdeckung.
- 3D-Schrift kann **kein „€“, „Ö“, „−“** → EUR, Umschreibung, „-“.
- `capmap`-Schlüssel = Worttext ohne Doppelpunkt am Ende. Counts mit `stroke: 8`; negative Werte über negatives `to`.
- Emoji 1f4c5 (Kalender) zeigt „JUL 17“ → nicht verwenden.
- Farben in compose4: inkl. `gold`. Musikdatei: `video-tools/v4/music_dez.mp3`.
- ElevenLabs: Creator-Plan; Sprache ~650–970 Credits, Musik ~900. Bei leerem Kontingent Nutzer informieren.

## Mac (ab 03.12.)
- Nutzer hat ein MacBook. Remote Control aus der Cloud gibt Ordner (noch) nicht frei → lokal rendern über eine **lokale
  Claude-Code-Sitzung** im Ordner `~/Claude`. `setup.sh` ist für Linux; auf macOS mit Homebrew (node, python, ffmpeg) + Playwright-Chromium einrichten.
