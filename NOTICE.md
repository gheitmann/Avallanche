# NOTICE

Avallanche for MediaPortal 1.39 is an unofficial community port.

## Original project

- Name: Avallanche (MediaPortal 1 skin, based on Avalon)
- Version used as the base: 1.6.0.9 (18.07.2014), repository package `Avallanche.zip`
- Author: sweborn
- Forum: https://forum.team-mediaportal.com/threads/avallanche-a-skin-based-on-avalon.119852
- Licence: the repository package ships no licence file. No licence is claimed;
  all rights in the design, artwork and XML remain with the author. This repository
  carries only the changes needed for MediaPortal 1.39 and the packaging metadata.

## Changes made for this port

1. 13 undefined font names added to `fonts.xml` as Avallanche aliases.
2. About 100 missing core textures mapped to Avallanche's own artwork; the
   media-control icons of `topbar.xml` mapped to the `topbar_*` artwork of
   Avalon 1.5.3 (13 PNGs copied from `gheitmann/Avalon`, same skin family);
   `hover_rockstar.png` scaled 1980x1080 -> 1920x1047.
3. `common.time.settings.xml` added from Avalon; dead imports
   (`Anime3_Notification.xml`, `common.overlay.weather.xml`) removed; empty
   `Themes/Themes.xml` removed.
4. Weather visibility bound to `plugin.isenabled(World Weather)`.
5. 106 `#Avallanche.*` labels replaced with the English strings from
   `Language/Avallanche/en.xml` (the setting plugin cannot run, see README).
6. `AvallancheConfig.dll` is not redistributed (kept in `tree/_disabled` for
   reference); the bundled old copies of `FanartHandler.dll` and
   `LatestMediaHandler.dll` are not shipped either.
7. Packaging metadata for MediaPortal 1.39 (extension id, English description,
   sections).

## Third-party rights

- MediaPortal is a trademark of its respective owners. This port is not affiliated
  with or endorsed by the MediaPortal team.
- The plugin windows in the skin belong to their respective plugin authors.
