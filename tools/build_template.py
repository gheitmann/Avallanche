# -*- coding: utf-8 -*-
"""Builds the MediaPortalExtension.xml for the Avallanche 1.6.2.0 (MP 1.39) port."""
from __future__ import annotations

import copy
import os
import uuid
import xml.etree.ElementTree as ET
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIN = os.path.join(ROOT, "tree", "Avallanche")
OTHER = os.path.join(ROOT, "tree", "_other")
ORIGINAL = os.path.join(ROOT, "_incoming", "Avallanche.zip")
OUT = os.path.join(ROOT, "packaging", "template.xml")
NS = uuid.UUID("9a4f1c27-6d3b-4e85-b0c2-7f5d8e1a6b34")
SKIN_DEST = r"%Skin%\Avallanche"
VERSION = (1, 6, 4, 0)


def relpath(path: str) -> str:
    return os.path.relpath(path, ROOT).replace(os.sep, "/")


def version(parent: ET.Element, major: int, minor: int, build: int, revision: int) -> ET.Element:
    for tag, value in (("Major", major), ("Minor", minor), ("Build", build), ("Revision", revision)):
        ET.SubElement(parent, tag).text = str(value)
    return parent


def dependency(items: ET.Element, kind: str, minimum, maximum, warn_only: bool, message: str) -> None:
    item = ET.SubElement(items, "DependencyItem")
    ET.SubElement(item, "Type").text = kind
    ET.SubElement(item, "Id")
    version(ET.SubElement(item, "MinVersion"), *minimum)
    version(ET.SubElement(item, "MaxVersion"), *maximum)
    ET.SubElement(item, "WarnOnly").text = "true" if warn_only else "false"
    ET.SubElement(item, "Message").text = message
    ET.SubElement(item, "Name").text = kind
    ET.SubElement(item, "Condition").text = "None"


def original_sections() -> ET.Element:
    with zipfile.ZipFile(ORIGINAL) as archive:
        root = ET.fromstring(archive.read("MediaPortalExtension.xml"))
    secs = copy.deepcopy(root.find("Sections"))
    for param in secs.iter("SectionParam"):
        if param.findtext("ValueType") == "File":
            v = param.find("Value")
            if v is not None:
                v.text = ""
    return secs


def main() -> None:
    files = []
    for dirpath, _, names in os.walk(SKIN):
        for name in sorted(names):
            full = os.path.join(dirpath, name)
            files.append((relpath(full), SKIN_DEST + "\\" + os.path.relpath(full, SKIN)))
    # _other enthaelt Ordner, die schon so heissen wie die MPEI-Platzhalter
    for dirpath, _, names in os.walk(OTHER):
        for name in sorted(names):
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, OTHER).replace(os.sep, "\\")
            files.append((relpath(full), rel))
    files.sort(key=lambda f: f[1].lower())

    root = ET.Element("PackageClass")
    ET.SubElement(root, "Version").text = "2.0"

    deps = ET.SubElement(ET.SubElement(root, "Dependencies"), "Items")
    message = ("Avallanche 1.6.4 targets MediaPortal 1.39. Other MP1 releases are unverified; "
               "continue only if the skin engine is available.")
    dependency(deps, "MediaPortal", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Installer", (1, 4, 0, 0), (1, 999, 999, 999), True, message)
    dependency(deps, "Skin", (1, 4, 0, 0), (1, 4, 0, 0), False, "Requires MP skin engine 1.4.0.0.")

    root.append(original_sections())

    general = ET.SubElement(root, "GeneralInfo")
    ET.SubElement(general, "Name").text = "Avallanche 1.6.4 (MP 1.39)"
    ET.SubElement(general, "Id").text = str(NS)
    ET.SubElement(general, "Author").text = "sweborn; 1.39 port by gheitmann"
    ET.SubElement(general, "HomePage").text = "https://github.com/gheitmann/Avallanche"
    ET.SubElement(general, "ForumPage").text = "https://forum.team-mediaportal.com/threads/avallanche-a-skin-based-on-avalon.119852"
    ET.SubElement(general, "UpdateUrl")
    version(ET.SubElement(general, "Version"), *VERSION)
    ET.SubElement(general, "ExtensionDescription").text = (
        "Avallanche - a 1920x1080 skin based on Avalon, with a light, clean design, fanart "
        "home layouts and a BasicHome editor. Unofficial MediaPortal 1.39 port (x86 and x64), "
        "original by sweborn.")
    ET.SubElement(general, "VersionDescription").text = (
        "1.6.4: myextensions2.xml, myextensions2info.xml and myextensions2settings.xml carry the invisible MPEIPlugin compatibility stub controls (10 Show Only Stable, 11 Show Only Compatible, 9 Screenshots). 1.6.3: myprograms.xml adapted to the 1.39 MyPrograms layout contract: the layout and views menu buttons are menubuttons (controls 2 and 5), refresh is control 4 and the window carries the invisible sort button stub (control 3). "
        "1.6.2: The skin now carries the plugin layouts and media it owns. 391 files that "
        "plugin packages used to install into the Avallanche skin folder (VeraControl, MyPipes, "
        "Frustration, Trakt, MySports, MyFilms, MyHexxagon, MyVideoImporter, MP-TVSeries, "
        "MovingPictures, WorldPlaces and 32 more plugins) are part of this package. "
        "ClickfinderProgramGuide.xml, movingpictures.xml and TVSeries.xml add the plugins' "
        "invisible compatibility stub controls; the rest of those layouts is unchanged. "
        "1.6.1: MediaPortal 1.39 port of Avallanche 1.6.0.9 (2014). The 13 font names the skin "
        "referenced but never defined (mediastream*, Font8, Font20, fontB16, font13tvg, "
        "font18bold, AvalonLight16, menu, -) are now defined in fonts.xml as Avallanche aliases. "
        "About 100 missing core textures mapped to Avallanche artwork; hover_rockstar.png "
        "scaled 1980x1080 -> 1920x1047; empty Themes/Themes.xml removed; dead imports "
        "(Anime3_Notification, common.overlay.weather) removed; common.time.settings.xml "
        "added from Avalon; weather blocks bound to plugin.isenabled(World Weather). "
        "AvallancheConfig.dll is not installed (blocks MediaPortal 1.39 on a Documents lookup, "
        "like AvalonConfig); its #Avallanche.* labels are baked in from Language/Avallanche/en.xml. "
        "The bundled old copies of FanartHandler and LatestMediaHandler are not shipped. "
        "1.6.0.9: last upstream release by sweborn.")
    ET.SubElement(general, "DevelopmentStatus").text = "Stable"
    ET.SubElement(general, "OnlineLocation")
    ET.SubElement(general, "ReleaseDate").text = "2026-12-24T00:00:00"
    ET.SubElement(general, "Tags").text = "skin,avallanche,1920x1080,fanart"
    ET.SubElement(general, "Location")
    ET.SubElement(general, "PlatformCompatibility").text = "AnyCPU"

    params = ET.SubElement(ET.SubElement(general, "Params"), "Items")
    for name, value, kind in (("Icon", "", "File"),
                              ("Online Icon", "", "String"),
                              ("Configuration file", "", "Template"),
                              ("Online Screenshots", "", "String"),
                              ("Force to uninstall on update", "no", "Bool")):
        param = ET.SubElement(params, "SectionParam", Name=name)
        ET.SubElement(param, "Value").text = value
        ET.SubElement(param, "ValueType").text = kind

    items = ET.SubElement(ET.SubElement(root, "Groups"), "Items")
    for group_name, description, prefix in (
            ("Skin files", "Skin, media, logos and BasicHome layouts", SKIN_DEST),
            ("Fonts, language and plugin DLLs", "Avallanche fonts, languages, AvallancheEditor", None)):
        group = ET.SubElement(items, "GroupItem", Name=group_name)
        ET.SubElement(group, "DisplayName").text = group_name
        ET.SubElement(group, "DefaulChecked").text = "true"
        ET.SubElement(group, "Description").text = description
        file_items = ET.SubElement(ET.SubElement(group, "Files"), "Items")
        for local, destination in files:
            if prefix and not destination.startswith(prefix):
                continue
            if prefix is None and destination.startswith(SKIN_DEST):
                continue
            name = os.path.basename(local)
            item = ET.SubElement(file_items, "FileItem",
                                 InstallType="CopyFile", SystemFile="false", Modified="true")
            ET.SubElement(item, "Param1")
            ET.SubElement(item, "UpdateOption").text = (
                "NeverOverwrite" if name.lower() in ("skinsettings.xml", "avalon.settings.xml")
                else "AlwaysOverwrite")
            ET.SubElement(item, "LocalFileName").text = local
            uid = uuid.uuid5(NS, local)
            ET.SubElement(item, "ZipFileName").text = "Installer{CopyFile}\\{%s}-%s" % (uid, name)
            ET.SubElement(item, "DestinationFilename").text = destination

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    ET.ElementTree(root).write(OUT, encoding="utf-8", xml_declaration=True)
    print("%d payload entries -> %s" % (len(files), OUT))


if __name__ == "__main__":
    main()
