# Damals um Acht: eine neue Folge machen

Deutsche Geschichts-Shorts (1080x1920, Ziel 40 bis 45 s, höchstens 50 s). Jede Folge spielt ab 8 Uhr früh an einem Tag der Geschichte, in Du-Form. Alles ist selbst gezeichnet, kein fremdes Material.

## Ablauf
1. `./setup.sh` (Schrift, Stimme Supertonic 3, Sprecher 5, vom Besitzer gewählt, Spracherkennung).
2. In `plan.json` nachsehen, welche Folgen es gibt. Nächstes Thema aus `themen.md` nehmen (oberstes offenes) oder ein besseres, falls ein runder Jahrestag passt. Kein Thema zweimal.
3. Recherche: jede Zahl, Uhrzeit und Behauptung braucht zwei seriöse Quellen (Museen, Unis, Lexika, große Medien). Unklares weglassen oder mit „rund“ kennzeichnen. Nichts erfinden, keine erfundenen Zitate. Quellen kommen in `plan.json`.
4. `folgen/NAME_JAHR.py` schreiben, Muster: `folgen/karibik_1492.py` (neuer Aufbau mit Aufhänger); ältere Folgen nur für Motive. Bausteine in `kit/art.py`.
5. `python3 kit/engine.py folgen/NAME_JAHR.py stills`, den Kontaktbogen ANSEHEN und Fehler beheben: Motive erkennbar, nichts abgeschnitten, Text lesbar, Figuren heben sich ab.
6. `python3 kit/engine.py folgen/NAME_JAHR.py all`. Dauert etwa 5 Minuten. Ausgabe der Sprachprüfung lesen: steht dort UNDEUTLICH, den Satz umformulieren oder lautnah schreiben (Bildtext bleibt richtig) und neu starten. Danach den Kontaktbogen noch einmal ansehen.
7. Folge, Video und `plan.json` committen und nach `main` pushen.
8. Hochladen (siehe unten).

## Aufbau einer Folge
- 7 bis 8 Szenen, zusammen 40 bis 45 Sekunden. Lieber einen Fakt weglassen als länger werden.
- Szene 1 ist der Aufhänger (3 bis 4 s): Gefahr, Rätsel oder Folge des Tages in höchstens zwei kurzen Sätzen, mit dem stärksten Bild der Folge. Beispiele: „Drei fremde Schiffe liegen vor deiner Insel. Heute ändert sich alles.“ oder „In wenigen Stunden brennt dieses Luftschiff.“ Kein Vorgeplänkel, keine Übertreibung, die die Folge nicht einlöst.
- Szene 2: „Du wachst in X auf. Es ist acht Uhr früh, im Jahr …“ in EINEM Zug (rund 5 s), mit Blick aus dem Fenster oder der Tür. Danach Spannung, Wendepunkt, Ausgang.
- Grund (31.12.2026, mit dem Besitzer vereinbart): In den ersten vier Folgen mit Daten wischten rund 70 % in den ersten Sekunden weiter. Nach etwa 10 Folgen mit neuem Einstieg vergleichen (erste neue Folge: karibik_1492). Bis dahin Stil und Takt (1 Video pro Tag) nicht ändern.
- Der Abspann kommt automatisch.
- Jede Szene hat ein eigenes, sofort erkennbares Bild und mindestens eine Bewegung (`t` Sekunden, `p` 0..1). Neue Motive zeichnen, nicht nur alte Kulissen tauschen. Epoche beachten (Häuser, Kleidung, Fahrzeuge).
- Bildaufteilung: Text liegt bei y 180 bis 700, das Motiv ab y 850. Unterste 250 Punkte verdeckt YouTube teilweise.
- Farbwelt passend zur Folge wählen, damit sich die Videos unterscheiden.
- SCENES-Felder: `say` [(gesprochen, Anzahl Bildzeilen, Vergleichstext mit Ziffern)], `txt` (1 bis 3 Zeilen), `hl` farbige Zeile, `min` Sekunden, `hours` Uhrzeit oder Funktion, `booms` Knall-Zeitpunkte, `sfx` aus rumble, rain, wind, hoofs, steps, bells.
- Zahlen im gesprochenen Text ausschreiben.
- Der gesprochene Text soll klingen wie erzählt: kurze, natürliche Sätze, Abwechslung im Rhythmus, keine Schriftsprache.

## Inhaltliche Grenzen
- Keine drastische Gewalt, keine Verherrlichung, keine Hetze gegen Gruppen. Respektvoll bei Opfern.
- Keine heute lebenden Personen darstellen, keine aktuelle Politik, keine Hakenkreuze oder Parteisymbole.
- Keine nachgeahmten Logos, Figuren oder Filmszenen.

## Hochladen (Windsor.ai for Social Media, YouTube)
- Vorher `get_data` mit `channel_id`, `channel_title`: Die Kanal-ID MUSS `UCRiFg9B_gUwtG8FrnMg5wcA` sein („Damals um Acht“). Sonst nicht hochladen, sondern melden.
- `youtube_upload_video`: `video_url` = `https://raw.githubusercontent.com/johannesfelberbmx-ops/damals-um-acht-videos/main/videos/NAME-JAHR.mp4` (vorher prüfen, dass der Link die ganze Datei liefert), `privacy_status` public, ohne `publish_at` (sofort online, sobald der Tagesupload frei ist; Lauf täglich 9:10 Uhr Wiener Zeit), `category_id` 27, `made_for_kids` false.
- Titel unter 70 Zeichen, Muster „Ort Jahr: Du wachst … auf“. Beschreibung: 2 bis 3 Sätze, Frage an die Zuschauer, die Zeile „Bilder und Stimme sind mit KI erstellt.“, 3 Hashtags mit #Shorts.
- Genau EIN Video je Lauf. Schlägt der Upload mit unklarem Ergebnis fehl, zuerst `get_action_history` prüfen, nie blind wiederholen.
- Grenze: Im kostenlosen Windsor-Tarif geht nur 1 Upload pro Tag, der Zähler springt um Mitternacht Pazifikzeit zurück (9 Uhr in Wien). Die Meldung „daily YouTube upload limit“ ist kein Fehler: Folge bleibt auf `bereit` und kommt beim nächsten Lauf dran.
- `plan.json`: fertige Folgen zuerst mit `status` „bereit“, Titel, Beschreibung, Tags und Quellen eintragen. Nach geglücktem Upload `status` „hochgeladen“, `video_id` und `publish_at` setzen. Jede Änderung pushen.
