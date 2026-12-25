# Damals um Acht: eine neue Folge machen

Deutsche Geschichts-Shorts (1080x1920, höchstens 59 s). Jede Folge beginnt um 8 Uhr früh an einem Tag der Geschichte, in Du-Form. Alles ist selbst gezeichnet, kein fremdes Material.

## Ablauf
1. `./setup.sh` (Schrift, Stimme „Thorsten“ CC0, Spracherkennung).
2. In `plan.json` nachsehen, welche Folgen es gibt. Nächstes Thema aus `themen.md` nehmen (oberstes offenes) oder ein besseres, falls ein runder Jahrestag passt. Kein Thema zweimal.
3. Recherche: jede Zahl, Uhrzeit und Behauptung braucht zwei seriöse Quellen (Museen, Unis, Lexika, große Medien). Unklares weglassen oder mit „rund“ kennzeichnen. Nichts erfinden, keine erfundenen Zitate. Quellen kommen in `plan.json`.
4. `folgen/NAME_JAHR.py` schreiben, Muster: `folgen/pompeji_79.py`, `folgen/wien_1683.py`. Bausteine in `kit/art.py`.
5. `python3 kit/engine.py folgen/NAME_JAHR.py stills`, den Kontaktbogen ANSEHEN und Fehler beheben: Motive erkennbar, nichts abgeschnitten, Text lesbar, Figuren heben sich ab.
6. `python3 kit/engine.py folgen/NAME_JAHR.py all`. Dauert etwa 5 Minuten. Ausgabe der Sprachprüfung lesen: steht dort UNDEUTLICH, den Satz umformulieren oder lautnah schreiben (Bildtext bleibt richtig) und neu starten. Danach den Kontaktbogen noch einmal ansehen.
7. Folge, Video und `plan.json` committen und nach `main` pushen.
8. Hochladen und Sendezeit setzen (siehe unten).

## Aufbau einer Folge
- 8 bis 10 Szenen. Szene 1: „Du wachst in X auf. / Es ist acht Uhr früh. / Das Jahr: …“ mit einem Fensterblick, der zur Zeit passt. Danach Lage, Spannung, Wendepunkt, Ausgang. Der Abspann kommt automatisch.
- Jede Szene hat ein eigenes, sofort erkennbares Bild und mindestens eine Bewegung (`t` Sekunden, `p` 0..1). Neue Motive zeichnen, nicht nur alte Kulissen tauschen. Epoche beachten (Häuser, Kleidung, Fahrzeuge).
- Bildaufteilung: Text liegt bei y 180 bis 700, das Motiv ab y 850. Unterste 250 Punkte verdeckt YouTube teilweise.
- Farbwelt passend zur Folge wählen, damit sich die Videos unterscheiden.
- SCENES-Felder: `say` [(gesprochen, Anzahl Bildzeilen, Vergleichstext mit Ziffern)], `txt` (1 bis 3 Zeilen), `hl` farbige Zeile, `min` Sekunden, `hours` Uhrzeit oder Funktion, `booms` Knall-Zeitpunkte, `sfx` aus rumble, rain, wind, hoofs, steps, bells.
- Zahlen im gesprochenen Text ausschreiben.

## Inhaltliche Grenzen
- Keine drastische Gewalt, keine Verherrlichung, keine Hetze gegen Gruppen. Respektvoll bei Opfern.
- Keine heute lebenden Personen darstellen, keine aktuelle Politik, keine Hakenkreuze oder Parteisymbole.
- Keine nachgeahmten Logos, Figuren oder Filmszenen.

## Hochladen (Windsor.ai for Social Media, YouTube)
- Vorher `get_data` mit `channel_id`, `channel_title`: Die Kanal-ID MUSS `UCRiFg9B_gUwtG8FrnMg5wcA` sein („Damals um Acht“). Sonst nicht hochladen, sondern melden.
- `youtube_upload_video`: `video_url` = `https://raw.githubusercontent.com/johannesfelberbmx-ops/damals-um-acht-videos/main/videos/NAME-JAHR.mp4` (vorher prüfen, dass der Link die ganze Datei liefert), `privacy_status` private, `publish_at` = nächster freier Tag um 08:00 Uhr Wiener Zeit (Winter +01:00, Sommer +02:00), `category_id` 27, `made_for_kids` false.
- Titel unter 70 Zeichen, Muster „Ort Jahr: Du wachst … auf“. Beschreibung: 2 bis 3 Sätze, Frage an die Zuschauer, die Zeile „Bilder und Stimme sind mit KI erstellt.“, 3 Hashtags mit #Shorts.
- Genau EIN Video je Lauf. Schlägt der Upload mit unklarem Ergebnis fehl, zuerst `get_action_history` prüfen, nie blind wiederholen.
- Grenze: Im kostenlosen Windsor-Tarif geht nur 1 Upload pro Tag, der Zähler springt um Mitternacht Pazifikzeit zurück (9 Uhr in Wien). Die Meldung „daily YouTube upload limit“ ist kein Fehler: Folge bleibt auf `bereit` und kommt beim nächsten Lauf dran.
- `plan.json`: fertige Folgen zuerst mit `status` „bereit“, Titel, Beschreibung, Tags und Quellen eintragen. Nach geglücktem Upload `status` „hochgeladen“, `video_id` und `publish_at` setzen. Jede Änderung pushen.
