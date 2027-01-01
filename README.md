# Avallanche for MediaPortal 1.39

## Original project

- Original repository: https://forum.team-mediaportal.com/threads/avallanche-a-skin-based-on-avalon.119852
- Original author(s): sweborn
- Licence: No licence file was included in the original package; no licence is claimed and all rights remain with the author.
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

Unofficial port of the **Avallanche** skin (sweborn; based on Avalon) to
MediaPortal 1.39, x86 and x64. Avallanche is a light, clean 1920x1080 skin with
fanart home layouts and a BasicHome editor.

## Status

| Item | Value |
|---|---|
| Version | **1.6.12.1** (port of Avallanche 1.6.0.9, 18.07.2014) |
| Package | `dist/Avallanche-1.6.12.1-MP139.mpe1` - 2523 payload files, 191,408,898 bytes |
| Resolution | 1920x1080 (`references.xml`, skin engine 1.4.0.0) - no scaling needed |
| Verified in | MediaPortal 1.39 x64 and x86 (`Main: Skin is Avallanche using theme Skin default`) |

## Plugin layouts in the skin

Since 1.6.2 the package carries the plugin layouts and media the skin owns:
391 files that plugin packages used to install into the Avallanche folder
(VeraControl, MyPipes, Frustration, Trakt, MySports, MyFilms, MyHexxagon,
MyVideoImporter, MP-TVSeries, MovingPictures, WorldPlaces and 32 more plugins),
plus `ClickfinderProgramGuide.xml`, `movingpictures.xml` and `TVSeries.xml` with
the plugins' invisible compatibility stub controls appended to the existing
layouts.

Open: the older Avallanche layouts of six plugins do not define every control
the current plugin builds look up (`myextensions2.xml`, `MyFilms.xml`,
`myprograms.xml`, `ShowTimesGUI.xml`, `VolumeControl.xml`, `WorldClock.xml`).
Those plugin packages must keep shipping their own layouts until the skin
layouts are updated.

## 1.6.3 — MyPrograms layout

`myprograms.xml` adapted to the 1.39 MyPrograms layout contract: View-As is a menubutton (control 2), Switch View moves to the views menubutton (control 5), Refresh becomes control 4, and the window carries the invisible sort button stub (control 3). MyPrograms no longer logs missing control ids or button type conversion errors for Avallanche. P4 sweep after standalone install into both portable clients: MyPrograms window 3 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors.

## What the port changes

- **13 undefined font names** (`mediastream10/11c/11tc/13/12tcb/16tcb`, `Font8`,
  `Font20`, `fontB16`, `font13tvg`, `font18bold`, `AvalonLight16`, `menu`, `-`)
  added to `fonts.xml` as aliases of the Avallanche font.
- **About 100 missing textures** mapped to Avallanche's own artwork (dialogs,
  settings panel, list/checkbox textures, progress backgrounds, topbar buttons,
  toggles, playlist buttons). The media-control icons of `topbar.xml`
  (`back_*`, `play_*`, `pause_*`, `stop_*`, `rew_*`, `fastforward_*`, `skipback_*`,
  `skipforward_*`, `exit_*`, `minimize_*`, `nav_refresh_*`, `background_bar--`)
  were mapped to the `topbar_*` artwork of the sister skin Avalon 1.5.3
  (13 PNGs copied from `gheitmann/Avalon`). `hover_rockstar.png` was scaled from
  1980x1080 to 1920x1047.
- Dead imports removed (`Anime3_Notification.xml`, `common.overlay.weather.xml`);
  `common.time.settings.xml` added from Avalon. Empty `Themes/Themes.xml` removed.
- Weather blocks in `common.time*.xml` and `BasicHome.weather.xml` are bound to
  `plugin.isenabled(World Weather)` so "World Weather Lite" (1.39) does not show
  raw `#WorldWeather.*` tokens.
- **AvallancheConfig.dll is not installed** - like Avalon's config plugin it looks
  for `Documents\Team MediaPortal\MediaPortalDirs.xml` and shows a modal message
  box on MediaPortal 1.39 (which uses "Team Media Portal"), freezing the client.
  Its 106 `#Avallanche.*` labels were baked in from `Language/Avallanche/en.xml`.
- The BasicHome menu comes from `AvallancheEditor.dll` (process plugin, AnyCPU)
  and the default `%Config%\Avallanche.xml` shipped in the package.
- The bundled old copies of FanartHandler and LatestMediaHandler are not shipped.
- `%Thumbs%\CDArt` images (CD art placeholders) stay in the package; the skin
  refers to them with relative paths.

## Included binaries (all AnyCPU)

| File | Destination |
|---|---|
| `AvallancheEditor.dll` | `%Plugins%\process` |
| `Avallanche.xml` | `%Config%` |
| `CDArt\Movies\cd.png`, `CDArt\Music\CD.png` | `%Thumbs%` |

## Verification

| Check | Result |
|---|---|
| Static audit against 1.39 | 570 XML, 0 parse errors, 0 unknown fonts, 1531 images, 0 images > 1920 px, 0 missing imports, 62 unresolved texture names (plugin windows: Trakt, Clickfinder, Argus, MyFilms, mvCentral, TVSeries, MediaBrowser, MyTorrents, Anime3, BBCWeather, youtube, CDArt paths) |
| Client x64 | `Main: Skin is Avallanche using theme Skin default`, Basic Home with menu (Music, Weather, OnlineVideo, LiveTV, Video), 0 `SKIN: Missing`, 0 `[Error]` |
| Client x86 | same, 0 `SKIN: Missing` |

Note: with LatestMediaHandler enabled but no TV recordings present, the
LatestMediaHandler recording widgets in BasicHome show the raw
`#latestMediaHandler.tvrecordings.*` tokens - that is a property-data gap in the
test client, not a skin defect.

Credits: Avallanche by sweborn, based on Avalon by Team Maya (joostzilla, ncoh,
dlarge500). Port and fixes by gheitmann. MediaPortal is a trademark of its
respective owners.

## Changes

- 1.6.4.0: MPEIPlugin compatibility stub controls added to the Extensions layouts where the skin's older layout lacked the bound control ids (myextensions2.xml 9/10/11, myextensions2settings.xml 3, myextensions2info.xml 9); P4 sweep after standalone install into both portable clients: MPEIPlugin window 801 opens on all 21 complete skins x64 and x86 with 0 missing controls, 0 skin errors.

## ShowTimes layout (1.6.5.0)

The skin now owns the ShowTimes layout: `tree/Avallanche/ShowTimesGUI.xml` carries the per-skin layout ShowTimes 1.5.19 shipped, moved into the skin package. The older skin layout lacked the controls the plugin binds (listcontrol 50, headerLabel 51, detailsText 52, statusLabel 53, posterImage 55, fanartImage 56). ShowTimes 1.5.20 no longer ships skin files.

Package 1.6.5.0 rebuilt with the new layout (same payload file set). P4 sweep after standalone install into both portable clients: ShowTimes window 7111992 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-showtimes-fix-x64.log, logs/sweep-showtimes-fix-x86.log).

## MyFilms layout (1.6.6.0)

The skin carries the controls the MyFilms plugin binds (MyFilmsGUI.MyFilms [SkinControl] ids): `tree/Avallanche/MyFilms.xml` now has invisible compatibility stubs for the bound ids the layout lacked (BtnGlobalUpdates 8, loadingImage 22, logos 2001, 2002, m_SearchAnimation 2080). The stubs are 1x1 at -10,-10, visible no; no design changes. MyFilms 6.1.5.1 no longer ships skin files.

Package 1.6.6.0 rebuilt with the replaced layout member(s) (tree/Avallanche/MyFilms.xml); bytes otherwise identical to the previous package. P4 sweep after standalone install into both portable clients: MyFilms window 7986 opens on x64 and x86, 0 missing controls, 0 skin errors; no MyFilms layout or control type errors in MediaPortal.log (logs/sweep-myfilms-final-x64.log, logs/sweep-myfilms-final-x86.log).

## WorldPlaces layout (1.6.7.0)

WorldPlaces 2.1.22 no longer installs skin files; the skin owns its WorldPlaces layouts. `tree/Avallanche/WorldPlaces.xml`, `tree/Avallanche/WorldPlacesOverlay.xml` now carry WorldPlaces 2.1.22 layouts from the plugin repository Skins/Avallanche: status label id 8, list facade view, map image id 51 (#WorldPlaces.LocationItemMapImage), zoom button id 5 (#WorldPlaces.TranslationZoomMap), overlay #WorldPlaces.OverlayImage/#WorldPlaces.OverlayFooter.

Package 1.6.7.0 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: WorldPlaces window 7981 opens on all 21 selectable skins x64 and x86, 0 missing controls, 0 skin errors (logs/sweep-wp-fix-x64.log, logs/sweep-wp-fix-x86.log).

## WorldClock layout (1.6.8.0)

WorldClock 2.0.4 no longer installs skin files; the skin owns its WorldClock layout. `tree/Avallanche/WorldClock.xml` now carry the invisible compatibility stub controls for the WorldClock plugin's [SkinControl] bindings (4 headerLabel, 5 footerLabel, 6 profileLabel).

Package 1.6.8.0 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep after tree sync and after standalone install in both portable clients: WorldClock window 7978 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-worldclock-fix-x64.log, -x86.log, logs/sweep-worldclock-final-x64.log, -x86.log).

## MediaPortal 1.39 UI plugin layouts (1.6.9.0)

VolumeControl.xml now carries the VolumeControl 1.0.4 layout; they are the plugin projects' existing 1.39 per-skin layouts, the legacy layouts belonged to the discontinued upstream VolumeControl/PowerControl/ScreenControl/BingImage plugins (old window ids 7971/7983/7975/7974); the 1.39 plugin projects generated per-skin layouts for all maintained skins, the same layouts the other skins already carry. 

Package 1.6.9.0 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep after standalone install in both portable clients: VolumeControl (3362), PowerControl (3361), ScreenControl (3359), BingImage (3356) and MailTip (7970) windows open on the 8 rebuilt skins x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-ui133-x64.log, logs/sweep-ui133-x86.log, logs/sweep-ui133-amped-mailtip-x64.log).

## MyFilms detail layout compatibility (1.6.10.0)

MyFilms 6.1.5.1 no longer installs skin files; the skin owns its MyFilms layouts. `MyFilmsDetail.xml`, `MyFilmsDialogRating.xml` now carry the invisible MyFilms compatibility stubs the plugin binds ([SkinControl] fields of MyFilmsDetail / MyFilmsDialogSetRating: facadePersons 50, facadeMovieThumbs 51, ImgMovieThumbsDir 1002, dummyFacadeMovieThumbsAvailable 45, BtnMaj/BtnFirst/BtnLast 107/106/105, BtnTraktMenu 110, ImgDetFilm/ImgDetFilm2 2024/2023, ImgID2001/2002/2003/2012, ImgDD 2072, m_SearchAnimation 2080, ImgFanart/ImgFanartDir 1000/1001; rating dialog LblRating 5) and the rating heading (id 2) is a fadelabel like the plugin's own layout. Stubs are 1x1 at -10,-10 with `visible no`; no design changes. 

Package 1.6.10.0 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: MyFilmsDetail window 7987 and MyFilmsDialogRating window 7988 open on all 21 selectable skins x64 and x86, 0 missing controls, 0 type errors, 0 skin errors (logs/sweep-myfilms-detail-x64.log, logs/sweep-myfilms-detail-x86.log).

## MediaPortal 1.39 plugin layout fixes (1.6.11.0)

Round-2 plugin layout fixes for MediaPortal 1.39: `HTPCInfoSummary.xml`, `mvCentral.Playlist.xml`, `mvCentral.xml`. Control types in the plugin-owned [SkinControl] layouts match the classes the plugins cast to, missing textures are shipped by the skin, SleepControl (window 3360) and HTPCInfoSummary carry the controls the plugins bind.

Package 1.6.11.0 rebuilt with the replaced/added payload members; bytes otherwise identical to the previous package. Retested in both portable clients after the round-2 fixes; see mp-tools/final-verification for the per-case evidence.

## MailTip footer buttons (1.6.12.0)

`MailTip.xml`: the five footer buttons (control ids 2, 3, 4, 5, 9) are wider so "Loeschen/Papierkorb", "Alle loeschen", "Anhaenge speichern" and "Synchronisieren" are no longer clipped.

Package 1.6.12.0 rebuilt with the replaced layout member; bytes otherwise identical to the previous package.

## MediaPortal 1.39 REVIEW baseline fixes (1.6.12.1)

MediaPortal 1.39 skin layout fix.

* Add `SkinInfo.xml` (window 7982, MediaPortal.Plugins.mySkinInfo.GUISkinInfo) with the contract controls 0, 1, 2 and 3 (skin info page with Back control). The skin previously had no layout for window 7982, so the plugin window fell back to the missing-skin-file screen.
* Package 1.6.12.1 rebuilt with the added payload member; all other bytes unchanged.
* Retested in both portable MediaPortal 1.39 clients (x64/x86); the SkinInfo window opens with the skin info page and Escape returns to Basic Home.
