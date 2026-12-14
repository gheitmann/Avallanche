# Avallanche 1.6.0.9 — Port-Worksheet (MediaPortal 1.39)

Stand: fertig. Repo `gheitmann/Avallanche`, Release v1.6.1.0, Paket `Avallanche-1.6.1.0-MP139.mpe1`.

## Quelle

| | |
|---|---|
| Paket | `Avallanche.zip` (MPE1, 2131 Einträge, 4256 Dateien) |
| Version | 1.6.0.9, 18.07.2014, sweborn (basiert auf Avalon) |
| Forum | https://forum.team-mediaportal.com/threads/avallanche-a-skin-based-on-avalon.119852 |
| Auflösung | 1920x1080, references.xml 1.4.0.0 |

## Audit (vorher → nachher)

| Messung | vorher | jetzt |
|---|---|---|
| XML-Dateien | 570 | 570 |
| Parse-Fehler | 1 (leere `Themes\Themes.xml`) | 0 |
| unbekannte Fonts | 13 | 0 |
| fehlende Includes | 3 | 0 |
| Bilder > 1920 px | 1 (`hover_rockstar.png` 1980x1080) | 0 (1920x1047) |
| unaufgelöste Texturen | 145 | 62 (nur Plugin-Fenster) |

## Reparaturen

1. Fonts: 13 Namen in `fonts.xml` als Avallanche-Aliase (`mediastream10/11c/11tc/13/12tcb/16tcb`, `Font8`, `Font20`, `fontB16`, `font13tvg`, `font18bold`, `AvalonLight16`, `menu`, `-`).
2. Texturen (über 100 Ersetzungen in ~60 Dateien): Dialoge, Settings, Listen/Checkboxen, Fortschritt, Topbar-Buttons, Toggles, Playlist-Buttons auf Avallanche-Grafiken.
3. `topbar.xml`: 23 Media-Steuerungs-Icons auf Avalon-1.5.3-`topbar_*` umgebogen, 13 PNGs aus `gheitmann/Avalon` übernommen (gleiche Skin-Familie).
4. Includes: `common.time.settings.xml` aus Avalon kopiert; `Anime3_Notification.xml` und `common.overlay.weather.xml` (nicht existent) entfernt.
5. `Themes\Themes.xml` (0 B) entfernt.
6. Wetter-Guard: in `common.time*.xml` (4 Dateien) je 2 Blöcke an `plugin.isenabled(World Weather)` gebunden; `BasicHome.weather.xml` hatte den Guard bereits.
7. `AvallancheConfig.dll` (96 KB, AnyCPU) **nicht installiert**: gleicher Fehler wie `AvalonConfig.dll` (sucht `Documents\Team MediaPortal\MediaPortalDirs.xml`, 1.39 nutzt `Team Media Portal` → modale MessageBox → Client haengt am Splashscreen). 106 `#Avallanche.*`-Labels aus `Language/Avallanche/en.xml` eingebacken (56 Keys, 42 Dateien).
8. Alte Bündel-DLLs `FanartHandler.dll`, `LatestMediaHandler.dll` (Process) aus dem Paket entfernt (liegen in `tree/_disabled`).
9. BasicHome-Menü: `AvallancheEditor.dll` (Prozess-Plugin, AnyCPU) + `%Config%\Avallanche.xml` aus dem Originalpaket.

## Tests

| Lauf | Ergebnis |
|---|---|
| x64 | `Main: Skin is Avallanche using theme Skin default`, BasicHome-Menü (Music, Weather, OnlineVideo, LiveTV, Video), 0 `SKIN: Missing`, 0 Fehler |
| x86 | dito, 0 `SKIN: Missing` |

Bekannte Eigenheit im Testclient: mit aktivem LatestMediaHandler ohne TV-Aufnahmen zeigen die Aufnahme-Widgets rohe `#latestMediaHandler.tvrecordings.*`-Tokens (fehlende Daten, kein Skin-Defekt).

## Paket

2131 Dateien, 183.787.976 B, SHA-256 `0a671874ee364fed7157b5b657ed236420f21b888ebffdb5b847823f0eec6b92`.
