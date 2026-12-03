#!/usr/bin/env python3
"""
generate_site.py — Static site generator for AI Skills German Law.

Reads skills.json and SKILL.md files to generate a complete static website
in the site/ directory with skill pages, domain pages, getting-started guides,
how-to guides, reference pages, sitemap, robots.txt, llms.txt, and a 404 page.

Site shell (nav, structural copy, breadcrumbs, headings) is English.
Skill bodies (Zweck, Eingaben, ...) keep their original German content,
but the section H2 labels are rendered in English (Purpose, Inputs, ...).

Usage:
    python scripts/generate_site.py                          # Full site
    python scripts/generate_site.py --skill abmahnung        # One skill
    python scripts/generate_site.py --domain arbeitsrecht    # One domain
"""

import argparse
import json
import os
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from html import escape

# ---------------------------------------------------------------------------
# Paths and constants
# ---------------------------------------------------------------------------

SCRIPT_DIR = Path(__file__).resolve().parent
REPO_ROOT = SCRIPT_DIR.parent
SKILLS_JSON = REPO_ROOT / "skills.json"
SITE_DIR = REPO_ROOT / "site"
BASE_URL = "https://borghei.github.io/AI-Skills-German-Law"
GITHUB_URL = "https://github.com/borghei/AI-Skills-German-Law"
BRAND = "AI Skills German Law"
AUTHOR = "Borghei"

# ---------------------------------------------------------------------------
# Languages
#
# URL layout: English lives at the site root (those URLs are live and linked
# from README.md / skills.json, so they must not move). German lives under
# /de/ mirroring the same tree.
#
#   /            <-> /de/
#   /SKILLS/     <-> /de/SKILLS/
#   /guides/...  <-> /de/guides/...
#
# One sitemap.xml at the root covers both trees with hreflang alternates.
# ---------------------------------------------------------------------------

LANGS = ("en", "de")
OTHER_LANG = {"en": "de", "de": "en"}
OG_LOCALE = {"en": "en_US", "de": "de_DE"}
LANG_DIR = {"en": "", "de": "de"}


def lang_base(lang):
    """Absolute base URL for a language tree (no trailing slash)."""
    d = LANG_DIR[lang]
    return BASE_URL if not d else f"{BASE_URL}/{d}"


def url_for(lang, rel=""):
    """Absolute URL for a site-relative path (no leading slash).

    rel="" -> tree root; rel="SKILLS/" -> index; rel="SKILLS/a/b.html" -> page.
    """
    return f"{lang_base(lang)}/{rel}"


def out_path(lang, rel_file):
    """Filesystem output path for a site-relative file path."""
    d = LANG_DIR[lang]
    return SITE_DIR / rel_file if not d else SITE_DIR / d / rel_file


# ---------------------------------------------------------------------------
# STRINGS — every user-visible chrome/content string, per language.
#
# German copy targets German lawyers: Sie-form, established terminology
# (Rechtsgebiete, Erste Schritte, Anleitungen, Referenz, Schnelleinstieg).
# Skill *bodies* stay German in both trees — the legal content is German by
# nature. Only the surrounding UI, navigation and guide pages are translated.
# ---------------------------------------------------------------------------

STRINGS = {
    "en": {
        # -- chrome ---------------------------------------------------------
        "nav_skills": "Skills",
        "nav_getting_started": "Getting Started",
        "nav_guides": "Guides",
        "nav_reference": "Reference",
        "nav_github": "GitHub",
        "lang_switch_label": "Language",
        "lang_en": "EN",
        "lang_de": "DE",
        "lang_en_title": "English",
        "lang_de_title": "Deutsch",
        "footer_license": "Apache-2.0 OR MIT",
        "footer_built_by": "Built by",
        "bc_home": "Home",
        "bc_skills": "Skills",
        "bc_getting_started": "Getting Started",
        "bc_guides": "Guides",
        "bc_reference": "Reference",
        # -- shared fragments ------------------------------------------------
        "count_skills": "{n} skills",
        "count_skill_one": "1 skill",
        "count_tools": "{n} tools",
        "count_tool_one": "1 tool",
        "more_n": "+{n} more",
        "badge_references": "references",
        "search_placeholder_all": "Search {n} skills...",
        "search_placeholder_area": "Search {area} skills...",
        "german_content_note": (
            "Skill texts are in German on purpose: the deliverables (Abmahnung, Schriftsatz, "
            "Vermerk) have to be."
        ),
        # -- landing ---------------------------------------------------------
        "landing_title": "{brand}: AI skills for German legal practice and EU compliance",
        "landing_description": (
            "{areas} areas, {total} skills for Kanzleien, in-house counsel and compliance teams. "
            "Statutes linked to gesetze-im-internet.de and EUR-Lex, unchecked case law marked. "
            "Claude Code plugins; also usable in Claude.ai, ChatGPT and Gemini."
        ),
        "hero_title": "AI skills for German legal practice and EU compliance.",
        "hero_subtitle": (
            "Kündigung, Mieterhöhung, Einspruch, AVV, KI-VO. Each skill asks what decides "
            "the case, cites the statute, and marks every case citation it could not check. "
            "Install in Claude Code or paste into any AI chat."
        ),
        "stat_areas": "Areas",
        "stat_skills": "Skills",
        "stat_agents": "Subagents",
        "btn_browse_skills": "Browse skills",
        "btn_getting_started": "Getting started",
        "disclaimer": (
            "<strong>Not legal advice.</strong> Every output is a draft for review by a licensed "
            "Rechtsanwalt (&sect; 43a BRAO). Send Mandatsdaten only through a &sect; 203 "
            "StGB-compliant gateway, and verify case citations in Beck-Online, juris or openjur "
            "before use. Skill content may contain errors; the author accepts no liability."
        ),
        "featured_areas": "Featured Areas",
        "featured_areas_note": (
            "{areas} areas total covering substantive German law, Fachanwaltschaften, "
            "EU compliance frameworks, and specialty domains."
        ),
        "view_all_areas": "View all {areas} areas",
        # -- skills index ----------------------------------------------------
        "skills_index_title": "All Skills - {brand}",
        "skills_index_description": "{total} German-law and EU-compliance skills across {areas} areas.",
        "skills_catalog_h1": "Skill Catalog",
        "browse_by_area": "Browse by Area",
        "all_skills_h": "All Skills",
        "filter_all_areas": "All Areas",
        # -- area page -------------------------------------------------------
        "area_description": "{n} skills in {area}. {desc}",
        "area_desc_fallback": "Skills in the {area} area",
        # -- skill page ------------------------------------------------------
        "related_skills_in": "Related Skills in {area}",
        "view_skill_md": "View SKILL.md on GitHub",
        # -- 404 -------------------------------------------------------------
        "p404_title": "404 - Page Not Found",
        "p404_text": "The page you are looking for does not exist or has moved.",
        "btn_go_home": "Go home",
        "p404_other_tree": "Deutsche Fassung",
        # -- getting started -------------------------------------------------
        "gs_title": "Getting Started",
        "gs_subtitle": "Install an area and run your first skill.",
        # -- installation ----------------------------------------------------
        "install_title": "Installation",
        "install_subtitle": "Claude Code marketplace, a clone of the repo, or one area copied into your project.",
        # -- platforms -------------------------------------------------------
        "platforms_title": "Platforms",
        "platforms_subtitle": "Claude Code, Claude.ai, Gemini, ChatGPT and other assistants.",
        # -- quick start -----------------------------------------------------
        "qs_title": "Quick Start",
        "qs_subtitle": "From question to cited draft with one skill.",
        # -- guides ----------------------------------------------------------
        "authoring_title": "Authoring Skills",
        "authoring_subtitle": "Frontmatter, sections and citation rules for a new skill.",
        "bundles_title": "Bundles",
        "bundles_subtitle": "Group related skills into workflows that span multiple areas.",
        "custom_title": "Customization",
        "custom_subtitle": "Fork, override, and extend skills for your Kanzlei or compliance team.",
        "orch_title": "Orchestration",
        "orch_subtitle": "The researcher, drafter and reviewer subagents each area ships, and when Claude uses them.",
        # -- reference -------------------------------------------------------
        "ref_title": "Reference",
        "ref_subtitle": "Binding documentation that every skill in the repository follows.",
        # -- llms.txt --------------------------------------------------------
        "llms_tagline": (
            "Provider-neutral AI skills for German legal practice and EU compliance -- "
            "{total} skills across {areas} areas. Outputs in German; statute citations "
            "linked to gesetze-im-internet.de and EUR-Lex."
        ),
        "llms_website": "Website",
        "llms_repository": "Repository",
        "llms_license": "License",
        "llms_author": "Author",
        "llms_h_what": "## What This Is",
        "llms_what": (
            "Skills for German legal practice, one Claude Code plugin per area of law; also usable "
            "in Gemini and ChatGPT. Each skill asks first for the facts that change the result. Each "
            "area ships researcher, drafter and reviewer subagents. Statutes are linked; case law "
            "not checked against a source is marked [unverifiziert -- prüfen]. Outputs are drafts "
            "for review by a licensed Rechtsanwalt under § 43a BRAO."
        ),
        "llms_h_how": "## How to Use",
        "llms_h_areas": "## Areas",
        "llms_h_all": "## All Skills",
        "llms_h_lang": "## Languages",
        "llms_lang": (
            "This document describes the English site tree at {en_url}. "
            "A German tree with identical coverage is at {de_url} (llms.txt: {de_llms})."
        ),
    },
    "de": {
        # -- chrome ---------------------------------------------------------
        "nav_skills": "Skills",
        "nav_getting_started": "Erste Schritte",
        "nav_guides": "Anleitungen",
        "nav_reference": "Referenz",
        "nav_github": "GitHub",
        "lang_switch_label": "Sprache",
        "lang_en": "EN",
        "lang_de": "DE",
        "lang_en_title": "English",
        "lang_de_title": "Deutsch",
        "footer_license": "Apache-2.0 ODER MIT",
        "footer_built_by": "Erstellt von",
        "bc_home": "Startseite",
        "bc_skills": "Skills",
        "bc_getting_started": "Erste Schritte",
        "bc_guides": "Anleitungen",
        "bc_reference": "Referenz",
        # -- shared fragments ------------------------------------------------
        "count_skills": "{n} Skills",
        "count_skill_one": "1 Skill",
        "count_tools": "{n} Tools",
        "count_tool_one": "1 Tool",
        "more_n": "+{n} weitere",
        "badge_references": "Referenzen",
        "search_placeholder_all": "{n} Skills durchsuchen ...",
        "search_placeholder_area": "Skills in {area} durchsuchen ...",
        "german_content_note": (
            "Die Skill-Texte sind bewusst deutsch: Die Arbeitsergebnisse (Abmahnung, Schriftsatz, "
            "Vermerk) müssen es auch sein."
        ),
        # -- landing ---------------------------------------------------------
        "landing_title": "{brand}: KI-Skills für die deutsche Rechtspraxis und EU-Compliance",
        "landing_description": (
            "{areas} Rechtsgebiete, {total} Skills für Kanzleien, Rechtsabteilungen und Compliance-Teams. "
            "Normen verlinkt auf gesetze-im-internet.de und EUR-Lex, ungeprüfte Rechtsprechung gekennzeichnet. "
            "Claude-Code-Plugins; auch in Claude.ai, ChatGPT und Gemini nutzbar."
        ),
        "hero_title": "KI-Skills für die deutsche Rechtspraxis und EU-Compliance.",
        "hero_subtitle": (
            "Kündigung, Mieterhöhung, Einspruch, AVV, KI-VO. Jeder Skill fragt, was den Fall "
            "entscheidet, belegt die Norm und kennzeichnet jede Fundstelle, die er nicht prüfen "
            "konnte. In Claude Code installieren oder in jeden KI-Chat einfügen."
        ),
        "stat_areas": "Rechtsgebiete",
        "stat_skills": "Skills",
        "stat_agents": "Subagenten",
        "btn_browse_skills": "Skills durchsuchen",
        "btn_getting_started": "Erste Schritte",
        "disclaimer": (
            "<strong>Keine Rechtsberatung.</strong> Jede Ausgabe ist ein Entwurf zur Prüfung durch "
            "eine zugelassene Rechtsanwältin oder einen zugelassenen Rechtsanwalt (&sect; 43a BRAO). "
            "Mandatsdaten nur über ein &sect; 203 StGB-konformes Gateway verarbeiten und "
            "Rechtsprechungsnachweise vor der Verwendung in Beck-Online, juris oder openjur prüfen. "
            "Die Skills können Fehler enthalten; der Autor übernimmt keine Haftung."
        ),
        "featured_areas": "Ausgewählte Rechtsgebiete",
        "featured_areas_note": (
            "Insgesamt {areas} Rechtsgebiete: materielles deutsches Recht, Fachanwaltschaften, "
            "EU-Compliance-Rahmenwerke und Spezialgebiete."
        ),
        "view_all_areas": "Alle {areas} Rechtsgebiete ansehen",
        # -- skills index ----------------------------------------------------
        "skills_index_title": "Alle Skills - {brand}",
        "skills_index_description": "{total} Skills zum deutschen Recht und zur EU-Compliance in {areas} Rechtsgebieten.",
        "skills_catalog_h1": "Skill-Katalog",
        "browse_by_area": "Nach Rechtsgebiet",
        "all_skills_h": "Alle Skills",
        "filter_all_areas": "Alle Rechtsgebiete",
        # -- area page -------------------------------------------------------
        "area_description": "{n} Skills im Rechtsgebiet {area}. {desc}",
        "area_desc_fallback": "Skills im Rechtsgebiet {area}",
        # -- skill page ------------------------------------------------------
        "related_skills_in": "Verwandte Skills in {area}",
        "view_skill_md": "SKILL.md auf GitHub ansehen",
        # -- 404 -------------------------------------------------------------
        "p404_title": "404 - Seite nicht gefunden",
        "p404_text": "Die aufgerufene Seite existiert nicht oder wurde verschoben.",
        "btn_go_home": "Zur Startseite",
        "p404_other_tree": "English version",
        # -- getting started -------------------------------------------------
        "gs_title": "Erste Schritte",
        "gs_subtitle": "Ein Rechtsgebiet installieren und den ersten Skill ausführen.",
        # -- installation ----------------------------------------------------
        "install_title": "Installation",
        "install_subtitle": "Claude-Code-Marketplace, ein Klon des Repositorys oder ein Rechtsgebiet als Kopie im eigenen Projekt.",
        # -- platforms -------------------------------------------------------
        "platforms_title": "Plattformen",
        "platforms_subtitle": "Claude Code, Claude.ai, Gemini, ChatGPT und weitere Assistenten.",
        # -- quick start -----------------------------------------------------
        "qs_title": "Schnelleinstieg",
        "qs_subtitle": "Mit einem Skill von der Frage zum belegten Entwurf.",
        # -- guides ----------------------------------------------------------
        "authoring_title": "Skills schreiben",
        "authoring_subtitle": "Frontmatter, Abschnitte und Zitierregeln für einen neuen Skill.",
        "bundles_title": "Bundles",
        "bundles_subtitle": "Zusammengehörige Skills zu Arbeitsabläufen über mehrere Rechtsgebiete hinweg bündeln.",
        "custom_title": "Anpassung",
        "custom_subtitle": "Skills forken, überschreiben und an Ihre Kanzlei oder Ihr Compliance-Team anpassen.",
        "orch_title": "Orchestrierung",
        "orch_subtitle": "Die Subagenten Researcher, Drafter und Reviewer jedes Rechtsgebiets und wann Claude sie einsetzt.",
        # -- reference -------------------------------------------------------
        "ref_title": "Referenz",
        "ref_subtitle": "Verbindliche Dokumentation, der jeder Skill des Repositorys folgt.",
        # -- llms.txt --------------------------------------------------------
        "llms_tagline": (
            "Anbieterneutrale KI-Skills für die deutsche Rechtspraxis und EU-Compliance -- "
            "{total} Skills in {areas} Rechtsgebieten. Ausgaben auf Deutsch; Normzitate verlinkt "
            "auf gesetze-im-internet.de und EUR-Lex."
        ),
        "llms_website": "Website",
        "llms_repository": "Repository",
        "llms_license": "Lizenz",
        "llms_author": "Autor",
        "llms_h_what": "## Worum es geht",
        "llms_what": (
            "Skills für die deutsche Rechtspraxis, ein Claude-Code-Plugin je Rechtsgebiet; auch in "
            "Gemini und ChatGPT nutzbar. Jeder Skill fragt zuerst nach den Angaben, die das Ergebnis "
            "ändern. Jedes Rechtsgebiet bringt die Subagenten Researcher, Drafter und Reviewer mit. "
            "Normen sind verlinkt; nicht an der Quelle geprüfte Rechtsprechung ist als "
            "[unverifiziert -- prüfen] gekennzeichnet. Ausgaben sind Entwürfe zur Prüfung durch eine "
            "zugelassene Rechtsanwältin oder einen zugelassenen Rechtsanwalt nach § 43a BRAO."
        ),
        "llms_h_how": "## Verwendung",
        "llms_h_areas": "## Rechtsgebiete",
        "llms_h_all": "## Alle Skills",
        "llms_h_lang": "## Sprachen",
        "llms_lang": (
            "Dieses Dokument beschreibt den deutschen Seitenbaum unter {de_url}. "
            "Ein englischer Baum mit identischem Umfang liegt unter {en_url} (llms.txt: {en_llms})."
        ),
    },
}


def T(lang, key, **kw):
    """Look up a UI string. Raises loudly on a missing language or key."""
    try:
        table = STRINGS[lang]
    except KeyError:
        raise KeyError(f"STRINGS: unknown language {lang!r}") from None
    try:
        s = table[key]
    except KeyError:
        raise KeyError(f"STRINGS[{lang!r}]: missing key {key!r}") from None
    return s.format(**kw) if kw else s


def _assert_strings_parity():
    """Both language tables must define exactly the same keys."""
    en, de = set(STRINGS["en"]), set(STRINGS["de"])
    if en != de:
        raise KeyError(
            "STRINGS key mismatch — en-only: {} | de-only: {}".format(
                sorted(en - de), sorted(de - en)
            )
        )


def n_skills(lang, n):
    """'1 skill' / '{n} skills' with correct German forms."""
    return T(lang, "count_skill_one") if n == 1 else T(lang, "count_skills", n=n)


def n_tools(lang, n):
    return T(lang, "count_tool_one") if n == 1 else T(lang, "count_tools", n=n)

# ---------------------------------------------------------------------------
# Inline SVG icons (16x16 line icons)
# ---------------------------------------------------------------------------

SVG_ICONS = {
    "arrow-right": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="12 5 19 12 12 19"/></svg>',
    "github": '<svg width="16" height="16" viewBox="0 0 24 24" fill="currentColor"><path d="M12 0C5.37 0 0 5.37 0 12c0 5.31 3.435 9.795 8.205 11.385.6.105.825-.255.825-.57 0-.285-.015-1.23-.015-2.235-3.015.555-3.795-.735-4.035-1.41-.135-.345-.72-1.41-1.23-1.695-.42-.225-1.02-.78-.015-.795.945-.015 1.62.87 1.845 1.23 1.08 1.815 2.805 1.305 3.495.99.105-.78.42-1.305.765-1.605-2.67-.3-5.46-1.335-5.46-5.925 0-1.305.465-2.385 1.23-3.225-.12-.3-.54-1.53.12-3.18 0 0 1.005-.315 3.3 1.23.96-.27 1.98-.405 3-.405s2.04.135 3 .405c2.295-1.56 3.3-1.23 3.3-1.23.66 1.65.24 2.88.12 3.18.765.84 1.23 1.905 1.23 3.225 0 4.605-2.805 5.625-5.475 5.925.435.375.81 1.095.81 2.22 0 1.605-.015 2.895-.015 3.3 0 .315.225.69.825.57A12.02 12.02 0 0024 12c0-6.63-5.37-12-12-12z"/></svg>',
    "tools": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 000 1.4l1.6 1.6a1 1 0 001.4 0l3.77-3.77a6 6 0 01-7.94 7.94l-6.91 6.91a2.12 2.12 0 01-3-3l6.91-6.91a6 6 0 017.94-7.94l-3.76 3.76z"/></svg>',
    "folder": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 19a2 2 0 01-2 2H4a2 2 0 01-2-2V5a2 2 0 012-2h5l2 3h9a2 2 0 012 2z"/></svg>',
    "terminal": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="4 17 10 11 4 5"/><line x1="12" y1="19" x2="20" y2="19"/></svg>',
    "search": '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>',
    "external": '<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M18 13v6a2 2 0 01-2 2H5a2 2 0 01-2-2V8a2 2 0 012-2h6"/><polyline points="15 3 21 3 21 9"/><line x1="10" y1="14" x2="21" y2="3"/></svg>',
    "book": '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>',
}

# ---------------------------------------------------------------------------
# Data loading
# ---------------------------------------------------------------------------

def count_agents():
    """Number of subagent files shipped under plugins/*/agents/ (live, never hardcoded)."""
    return len(list((REPO_ROOT / "plugins").glob("*/agents/*.md")))


def load_catalog():
    """Load skills.json catalog."""
    with open(SKILLS_JSON, "r", encoding="utf-8") as f:
        return json.load(f)


def load_skill_md(skill_path):
    """Read a SKILL.md file and return its raw text, or empty string."""
    full = REPO_ROOT / skill_path
    if full.exists():
        return full.read_text(encoding="utf-8")
    return ""


# ---------------------------------------------------------------------------
# DOMAIN_META — built from skills.json `domains` dict at script start
# ---------------------------------------------------------------------------

def build_domain_meta(catalog):
    """Build DOMAIN_META from skills.json's `domains` dict."""
    meta = {}
    for key, info in catalog.get("domains", {}).items():
        meta[key] = {
            "label": info.get("label", key.replace("-", " ").title()),
            "desc": info.get("desc", ""),
            "count": info.get("count", 0),
            "tools": info.get("tools", 0),
        }
    return meta


# DOMAIN_META gets populated in main(); accessed via the helpers below.
DOMAIN_META = {}


# ---------------------------------------------------------------------------
# Section title map — German source → English UI heading
# (Body content stays German, headings render in English.)
# ---------------------------------------------------------------------------

GERMAN_TO_ENGLISH_HEADING = {
    # H2-level section names in SKILL.md
    "zweck": "Purpose",
    "zuerst klären": "Clarify first",
    "eingaben": "Inputs",
    "sub-agent-architektur": "Sub-Agent Architecture",
    "ablauf": "Process",
    "quellen": "Sources",
    "quellen und zitierweise": "Sources and Citations",
    "ausgabeformat": "Output Format",
    "risiken": "Risks",
    "risiken / typische fehler": "Risks and Common Mistakes",
    "typische fehler": "Common Mistakes",
    # Less common but seen in some skills:
    "vorgehen": "Process",
    "tools": "Tools",
    "rechtsgrundlagen": "Legal Basis",
    "abgrenzung": "Scope",
    "beispiele": "Examples",
}


def translate_heading(german_title, lang="en"):
    """Map a German H2 heading to its English UI equivalent.

    Only applies in the English tree. In the German tree the original headings
    (Zweck, Eingaben, Ablauf, Quellen, Ausgabeformat, Risiken / typische Fehler)
    are already correct German and are kept verbatim.
    """
    title = german_title.strip()
    if lang != "en":
        return title
    return GERMAN_TO_ENGLISH_HEADING.get(title.lower(), title)


# ---------------------------------------------------------------------------
# Minimal Markdown → HTML conversion (regex-based; no external deps)
# ---------------------------------------------------------------------------

def _md_inline(text):
    """Inline markdown: links, bold, italics, inline code."""
    # Inline code first (so its contents are not further parsed)
    placeholders = []

    def _stash(m):
        placeholders.append(f"<code>{escape(m.group(1))}</code>")
        return f"\x00{len(placeholders) - 1}\x00"

    text = re.sub(r"`([^`]+)`", _stash, text)
    # Now escape the rest
    text = escape(text, quote=False)
    # Bold **x** and __x__
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"__([^_]+)__", r"<strong>\1</strong>", text)
    # Italic *x* and _x_
    text = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"(?<![A-Za-z0-9_])_([^_\n]+)_(?![A-Za-z0-9_])", r"<em>\1</em>", text)
    # Links [text](url)
    text = re.sub(
        r"\[([^\]]+)\]\(([^)]+)\)",
        lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>',
        text,
    )
    # Restore inline code placeholders
    for i, ph in enumerate(placeholders):
        text = text.replace(f"\x00{i}\x00", ph)
    return text


def md_to_html(md_text):
    """Convert a Markdown string to HTML.

    Supports: H2/H3 (skipped — caller already renders section headings),
    paragraphs, unordered/ordered lists, GFM tables, fenced code blocks,
    blockquotes, inline links/bold/italic/code, and horizontal rules.
    """
    lines = md_text.splitlines()
    out = []
    i = 0
    n = len(lines)

    def _is_blank(s):
        return s.strip() == ""

    while i < n:
        line = lines[i]

        # Fenced code
        m = re.match(r"^```(\w*)\s*$", line)
        if m:
            i += 1
            buf = []
            while i < n and not re.match(r"^```\s*$", lines[i]):
                buf.append(lines[i])
                i += 1
            if i < n:
                i += 1  # consume closing fence
            code_html = escape("\n".join(buf))
            out.append(f"<pre><code>{code_html}</code></pre>")
            continue

        # Horizontal rule
        if re.match(r"^---+\s*$", line) and (i + 1 >= n or _is_blank(lines[i + 1])):
            # Skip — we use section H2s as visual dividers
            i += 1
            continue

        # Headings inside body — render as H3 (the outer H2 is the section title)
        m = re.match(r"^####\s+(.+)$", line)
        if m:
            out.append(f"<h4>{_md_inline(m.group(1))}</h4>")
            i += 1
            continue
        m = re.match(r"^###\s+(.+)$", line)
        if m:
            out.append(f"<h3>{_md_inline(m.group(1))}</h3>")
            i += 1
            continue
        m = re.match(r"^##\s+(.+)$", line)
        if m:
            # Should not happen here (caller splits on H2s), but be safe.
            out.append(f"<h3>{_md_inline(m.group(1))}</h3>")
            i += 1
            continue

        # Tables (GFM)
        if "|" in line and i + 1 < n and re.match(r"^\s*\|?[\s\-:|]+\|[\s\-:|]+", lines[i + 1]):
            header_cells = [c.strip() for c in line.strip().strip("|").split("|")]
            i += 2  # skip header + separator
            rows = []
            while i < n and "|" in lines[i] and not _is_blank(lines[i]):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            thead = "<tr>" + "".join(f"<th>{_md_inline(c)}</th>" for c in header_cells) + "</tr>"
            tbody = "".join(
                "<tr>" + "".join(f"<td>{_md_inline(c)}</td>" for c in row) + "</tr>"
                for row in rows
            )
            out.append(f"<table><thead>{thead}</thead><tbody>{tbody}</tbody></table>")
            continue

        # Blockquote
        if line.startswith(">"):
            buf = []
            while i < n and lines[i].startswith(">"):
                buf.append(lines[i].lstrip(">").lstrip())
                i += 1
            out.append(f"<blockquote>{_md_inline(' '.join(buf))}</blockquote>")
            continue

        # Unordered list
        if re.match(r"^[-*]\s+", line):
            items = []
            while i < n and re.match(r"^[-*]\s+", lines[i]):
                item = re.sub(r"^[-*]\s+", "", lines[i])
                # Greedily consume continuation lines (indented or non-blank, non-list)
                i += 1
                while i < n and lines[i].startswith("  ") and not re.match(r"^\s*[-*]\s+", lines[i]):
                    item += " " + lines[i].strip()
                    i += 1
                items.append(f"<li>{_md_inline(item)}</li>")
            out.append(f"<ul>{''.join(items)}</ul>")
            continue

        # Ordered list
        if re.match(r"^\d+\.\s+", line):
            items = []
            while i < n and re.match(r"^\d+\.\s+", lines[i]):
                item = re.sub(r"^\d+\.\s+", "", lines[i])
                i += 1
                while i < n and lines[i].startswith("   ") and not re.match(r"^\s*\d+\.\s+", lines[i]):
                    item += " " + lines[i].strip()
                    i += 1
                items.append(f"<li>{_md_inline(item)}</li>")
            out.append(f"<ol>{''.join(items)}</ol>")
            continue

        # Blank line
        if _is_blank(line):
            i += 1
            continue

        # Paragraph (collect until blank/heading/list)
        buf = [line]
        i += 1
        while i < n and not _is_blank(lines[i]) and not re.match(
            r"^(#{1,4}\s+|[-*]\s+|\d+\.\s+|```|>|---+\s*$)", lines[i]
        ) and "|" not in lines[i]:
            buf.append(lines[i])
            i += 1
        out.append(f"<p>{_md_inline(' '.join(buf))}</p>")

    return "\n".join(out)


# ---------------------------------------------------------------------------
# SKILL.md parsing — split into sections by H2 headings
# ---------------------------------------------------------------------------

def parse_skill_md(md_text):
    """Strip YAML frontmatter and split the body into (german_heading, body_md) tuples.

    Also returns the intro paragraph that appears before the first H2 (if any).
    """
    # Strip frontmatter
    body = md_text
    if body.startswith("---"):
        end = body.find("\n---", 3)
        if end != -1:
            body = body[end + 4:].lstrip("\n")

    # Drop the leading H1 (skill name) if present
    body = re.sub(r"^#\s+[^\n]+\n+", "", body)

    sections = []
    intro_lines = []
    current_heading = None
    current_buf = []

    for line in body.splitlines():
        m = re.match(r"^##\s+(.+?)\s*$", line)
        if m:
            if current_heading is None:
                # Everything before the first H2 is the intro
                intro_lines = current_buf[:]
            else:
                sections.append((current_heading, "\n".join(current_buf).strip()))
            current_heading = m.group(1).strip()
            current_buf = []
        else:
            current_buf.append(line)

    if current_heading is not None:
        sections.append((current_heading, "\n".join(current_buf).strip()))
    else:
        intro_lines = current_buf[:]

    intro = "\n".join(intro_lines).strip()
    return intro, sections


# ---------------------------------------------------------------------------
# HTML template system
# ---------------------------------------------------------------------------

def _css():
    """Inline CSS — cream/terracotta design system matching Claude-Skills."""
    return """
:root {
  --bg: #faf9f5;
  --bg-secondary: #f0eee6;
  --text: #141413;
  --text-muted: #5e5d59;
  --accent: #d97757;
  --accent-deep: #c6613f;
  --border: rgba(20,20,19,0.1);
  --border-strong: rgba(20,20,19,0.18);
  --white: #ffffff;
  --radius: 8px;
  --radius-lg: 12px;
  --font-serif: Georgia, 'Times New Roman', serif;
  --font-sans: system-ui, -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
  --font-mono: 'SF Mono', SFMono-Regular, ui-monospace, 'Cascadia Code', Menlo, monospace;
  --max-width: 1200px;
  --shadow-sm: 0 1px 2px rgba(20,20,19,0.04);
  --shadow: 0 1px 3px rgba(20,20,19,0.06), 0 1px 2px rgba(20,20,19,0.04);
  --shadow-md: 0 4px 12px rgba(20,20,19,0.08), 0 1px 3px rgba(20,20,19,0.06);
}
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; -webkit-font-smoothing: antialiased; }
body {
  font-family: var(--font-sans);
  background: var(--bg);
  color: var(--text);
  line-height: 1.6;
  overflow-x: hidden;
}
a { color: var(--accent); text-decoration: none; transition: color 0.15s; }
a:hover { color: var(--accent-deep); }
.container { max-width: var(--max-width); margin: 0 auto; padding: 0 24px; }
code { font-family: var(--font-mono); font-size: 0.875em; }

/* Navbar */
.navbar {
  position: sticky; top: 0; z-index: 100;
  background: rgba(250,249,245,0.92); backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--border);
  padding: 14px 0;
}
.navbar .container { display: flex; align-items: center; justify-content: space-between; }
.nav-logo {
  font-family: var(--font-serif); font-weight: 700; font-size: 1.1rem;
  color: var(--text); letter-spacing: -0.01em;
}
.nav-logo:hover { color: var(--text); }
.nav-links { display: flex; gap: 28px; align-items: center; }
.nav-links a {
  color: var(--text-muted); font-size: 0.9rem; font-weight: 500;
  transition: color 0.15s;
}
.nav-links a:hover { color: var(--text); }
.nav-links a.active { color: var(--accent); }
.nav-links a.gh-link { display: inline-flex; align-items: center; gap: 5px; }

/* Language switcher */
.lang-switch {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 3px 10px; border: 1px solid var(--border-strong);
  border-radius: 20px; background: var(--white);
  font-family: var(--font-mono); font-size: 0.75rem; line-height: 1.4;
}
.lang-switch .lang-opt { font-weight: 600; letter-spacing: 0.02em; }
.lang-switch a.lang-opt { color: var(--text-muted); }
.lang-switch a.lang-opt:hover { color: var(--accent); }
.lang-switch .lang-opt.active { color: var(--accent); cursor: default; }
.lang-switch .lang-sep { color: var(--border-strong); }

/* Breadcrumbs */
.breadcrumbs { padding: 20px 0 0; font-size: 0.85rem; color: var(--text-muted); }
.breadcrumbs a { color: var(--text-muted); }
.breadcrumbs a:hover { color: var(--accent); }
.breadcrumbs .sep { margin: 0 8px; opacity: 0.4; }

/* Page header */
.page-header { padding: 48px 0 32px; }
.page-title {
  font-family: var(--font-serif); font-size: clamp(1.75rem, 4vw, 2.75rem);
  font-weight: 700; margin-bottom: 12px; letter-spacing: -0.02em;
  color: var(--text);
}
.page-subtitle { color: var(--text-muted); max-width: 760px; font-size: 1.05rem; line-height: 1.6; }

.count-badge {
  display: inline-block; font-family: var(--font-mono); font-size: 0.8rem;
  color: var(--accent); background: rgba(217,119,87,0.08);
  padding: 2px 10px; border-radius: 20px; margin-left: 8px;
  vertical-align: middle; font-weight: 500;
}

/* Search + Filter */
.filter-bar { display: flex; gap: 12px; flex-wrap: wrap; margin-bottom: 32px; }
.search-input {
  flex: 1; min-width: 200px; padding: 10px 14px 10px 38px;
  background: var(--white); border: 1px solid var(--border-strong);
  border-radius: var(--radius); color: var(--text); font-family: var(--font-sans);
  font-size: 0.9rem; outline: none; transition: border-color 0.2s, box-shadow 0.2s;
}
.search-input:focus { border-color: var(--accent); box-shadow: 0 0 0 3px rgba(217,119,87,0.1); }
.search-input::placeholder { color: var(--text-muted); }
.search-wrap { position: relative; flex: 1; min-width: 200px; }
.search-wrap svg { position: absolute; left: 12px; top: 50%; transform: translateY(-50%); color: var(--text-muted); pointer-events: none; }
.filter-select {
  padding: 10px 14px; background: var(--white); border: 1px solid var(--border-strong);
  border-radius: var(--radius); color: var(--text); font-family: var(--font-sans);
  font-size: 0.9rem; outline: none; cursor: pointer;
}
.filter-select:focus { border-color: var(--accent); box-shadow: 0 0 0 3px rgba(217,119,87,0.1); }

/* Card grid */
.skills-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; padding-bottom: 60px; }
.skill-card {
  background: var(--white); border: 1px solid var(--border);
  border-radius: var(--radius-lg); padding: 20px 22px;
  transition: border-color 0.2s, box-shadow 0.2s, transform 0.2s;
  display: flex; flex-direction: column;
}
.skill-card:hover {
  border-color: var(--border-strong);
  box-shadow: var(--shadow-md);
  transform: translateY(-2px);
}
.skill-card h3 { font-size: 0.95rem; font-weight: 600; margin-bottom: 6px; }
.skill-card h3 a { color: var(--text); }
.skill-card h3 a:hover { color: var(--accent); }
.skill-card p { font-size: 0.85rem; color: var(--text-muted); line-height: 1.55; flex: 1; }

/* Badges */
.badge-bar { display: flex; gap: 6px; flex-wrap: wrap; margin: 10px 0 6px; }
.badge {
  display: inline-flex; align-items: center; gap: 4px;
  font-family: var(--font-mono); font-size: 0.7rem; padding: 3px 9px;
  border-radius: 5px; font-weight: 500; white-space: nowrap;
}
.badge-domain { background: rgba(217,119,87,0.1); border: 1px solid rgba(217,119,87,0.2); color: var(--accent-deep); }
.badge-subdomain { background: rgba(20,20,19,0.04); border: 1px solid var(--border); color: var(--text-muted); }
.badge-version { background: rgba(20,20,19,0.03); border: 1px solid var(--border); color: var(--text-muted); }
.badge-tools { background: rgba(20,20,19,0.04); border: 1px solid var(--border); color: var(--text-muted); }
.badge-refs { background: rgba(217,119,87,0.06); border: 1px solid rgba(217,119,87,0.15); color: var(--accent); }

/* Tags */
.skill-meta { display: flex; gap: 6px; flex-wrap: wrap; margin-top: 8px; }
.tag {
  font-family: var(--font-mono); font-size: 0.65rem; padding: 2px 8px;
  background: var(--bg-secondary); border: 1px solid var(--border);
  border-radius: 4px; color: var(--text-muted);
}

.example-pills { display: flex; gap: 6px; flex-wrap: wrap; margin-top: 10px; }
.example-pill {
  font-family: var(--font-mono); font-size: 0.65rem; padding: 2px 7px;
  background: var(--bg-secondary); border: 1px solid var(--border);
  border-radius: 4px; color: var(--text-muted);
}

/* Skill detail page */
.skill-detail { padding-bottom: 80px; }
.skill-detail h2 {
  font-family: var(--font-serif); font-size: 1.4rem; font-weight: 700;
  margin: 40px 0 16px; padding-top: 16px;
  border-top: 1px solid var(--border); color: var(--text);
}
.skill-detail h3 { font-size: 1.05rem; font-weight: 600; margin: 20px 0 10px; color: var(--text); }
.skill-detail h4 { font-size: 0.95rem; font-weight: 600; margin: 16px 0 8px; color: var(--text); }
.skill-detail p, .skill-detail li { font-size: 0.95rem; color: var(--text-muted); line-height: 1.7; }
.skill-detail ul, .skill-detail ol { margin-left: 22px; margin-bottom: 16px; }
.skill-detail li { margin-bottom: 6px; }
.skill-detail blockquote {
  border-left: 3px solid var(--accent); padding: 6px 16px; margin: 12px 0;
  background: var(--bg-secondary); border-radius: 0 var(--radius) var(--radius) 0;
  color: var(--text-muted);
}
.skill-detail table {
  width: 100%; border-collapse: collapse; margin: 14px 0 22px;
  font-size: 0.9rem; background: var(--white);
  border: 1px solid var(--border); border-radius: var(--radius); overflow: hidden;
}
.skill-detail th, .skill-detail td {
  padding: 9px 12px; text-align: left; border-bottom: 1px solid var(--border);
  vertical-align: top;
}
.skill-detail th { background: var(--bg-secondary); font-weight: 600; color: var(--text); }
.skill-detail tr:last-child td { border-bottom: none; }
.skill-detail pre {
  background: var(--bg-secondary); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 16px 20px; overflow-x: auto;
  font-family: var(--font-mono); font-size: 0.85rem; line-height: 1.7;
  color: var(--text); margin: 12px 0 20px;
}
.skill-detail code {
  font-family: var(--font-mono); font-size: 0.85rem;
  background: var(--bg-secondary); padding: 2px 6px; border-radius: 4px;
}
.skill-detail pre code { background: none; padding: 0; }

/* Hero (used on landing) */
.hero { padding: 80px 0 60px; }
.hero-title {
  font-family: var(--font-serif); font-size: clamp(2rem, 5vw, 3.4rem);
  font-weight: 700; margin-bottom: 18px; letter-spacing: -0.02em;
  line-height: 1.15; color: var(--text);
}
.hero-subtitle { font-size: 1.15rem; color: var(--text-muted); max-width: 720px; line-height: 1.6; margin-bottom: 28px; }
.stat-row { display: flex; gap: 16px; flex-wrap: wrap; margin-bottom: 28px; color: var(--text-muted); font-size: 0.95rem; }
.stat-row .stat { display: inline-flex; align-items: center; gap: 6px; }
.stat-row .stat strong { color: var(--text); font-family: var(--font-mono); font-size: 1rem; }
.hero-actions { display: flex; gap: 12px; flex-wrap: wrap; }

.disclaimer {
  background: rgba(217,119,87,0.06); border: 1px solid rgba(217,119,87,0.18);
  border-left: 4px solid var(--accent); border-radius: var(--radius);
  padding: 16px 20px; font-size: 0.9rem; color: var(--text-muted);
  margin: 24px 0 40px;
}
.disclaimer strong { color: var(--text); }

/* Buttons */
.btn {
  display: inline-flex; align-items: center; gap: 6px;
  padding: 10px 18px; border-radius: var(--radius); font-size: 0.9rem;
  font-weight: 500; font-family: var(--font-sans);
  border: 1px solid transparent; cursor: pointer;
  transition: background 0.15s, color 0.15s, box-shadow 0.15s;
  text-decoration: none;
}
.btn-primary { background: var(--text); color: var(--bg); border-color: var(--text); }
.btn-primary:hover { background: #2a2a28; color: var(--bg); box-shadow: var(--shadow); }
.btn-secondary { background: transparent; color: var(--text); border-color: var(--border-strong); }
.btn-secondary:hover { background: var(--bg-secondary); color: var(--text); box-shadow: var(--shadow-sm); }

.section-heading {
  font-family: var(--font-serif); font-size: 1.4rem; font-weight: 700;
  margin: 30px 0 20px; color: var(--text);
}

/* Content pages (getting-started / guides / reference) */
.content-page { padding-bottom: 80px; max-width: 760px; }
.content-page h2 {
  font-family: var(--font-serif); font-size: 1.4rem; font-weight: 700;
  margin: 36px 0 14px; color: var(--text);
}
.content-page h3 { font-size: 1.1rem; font-weight: 600; margin: 22px 0 10px; color: var(--text); }
.content-page p, .content-page li { font-size: 0.98rem; color: var(--text-muted); line-height: 1.7; }
.content-page ul, .content-page ol { margin: 8px 0 18px 22px; }
.content-page li { margin-bottom: 6px; }
.content-page pre {
  background: var(--bg-secondary); border: 1px solid var(--border);
  border-radius: var(--radius); padding: 14px 18px; overflow-x: auto;
  font-family: var(--font-mono); font-size: 0.85rem; line-height: 1.7;
  margin: 12px 0 22px;
}
.content-page code {
  font-family: var(--font-mono); font-size: 0.88rem;
  background: var(--bg-secondary); padding: 2px 6px; border-radius: 4px;
}
.content-page pre code { background: none; padding: 0; }
.content-page table {
  width: 100%; border-collapse: collapse; margin: 16px 0;
  border: 1px solid var(--border); border-radius: var(--radius); overflow: hidden;
}
.content-page th, .content-page td {
  padding: 9px 12px; text-align: left; border-bottom: 1px solid var(--border);
}
.content-page th { background: var(--bg-secondary); font-weight: 600; color: var(--text); }

.cards-row { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; margin: 16px 0 28px; }
.mini-card {
  background: var(--white); border: 1px solid var(--border);
  border-radius: var(--radius-lg); padding: 18px 20px;
  transition: border-color 0.2s, box-shadow 0.2s, transform 0.2s;
}
.mini-card:hover { border-color: var(--border-strong); box-shadow: var(--shadow-md); transform: translateY(-2px); }
.mini-card h3 { font-size: 0.95rem; font-weight: 600; margin: 0 0 6px; color: var(--text); }
.mini-card p { font-size: 0.85rem; color: var(--text-muted); line-height: 1.55; margin: 0; }
.mini-card a.view-link { display: inline-flex; align-items: center; gap: 4px; font-size: 0.8rem; margin-top: 10px; color: var(--accent); }

/* Footer */
.footer {
  padding: 36px 0; border-top: 1px solid var(--border); margin-top: 40px;
  background: var(--bg);
}
.footer-inner { display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 16px; }
.footer-links { display: flex; align-items: center; gap: 12px; font-size: 0.85rem; color: var(--text-muted); }
.footer-links a { color: var(--text-muted); }
.footer-links a:hover { color: var(--accent); }
.footer-sep { color: var(--border-strong); }
.footer-credit { font-size: 0.85rem; color: var(--text-muted); }
.footer-credit a { color: var(--text); font-weight: 600; }

/* Related skills */
.related-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; margin-top: 16px; }

@media (max-width: 768px) {
  .skills-grid, .related-grid { grid-template-columns: repeat(2, 1fr); }
  .cards-row { grid-template-columns: 1fr; }
  .nav-links { gap: 14px; }
}
@media (max-width: 480px) {
  .skills-grid, .related-grid { grid-template-columns: 1fr; }
  .filter-bar { flex-direction: column; }
  .nav-links a:not(.gh-link) { font-size: 0.85rem; }
  /* On a phone the serif wordmark wrapped to four lines and the links pushed
     the language switcher off the right edge. Stack the bar, keep the wordmark
     on one line, and let the links scroll horizontally instead of overflowing. */
  .navbar .container { flex-direction: column; align-items: flex-start; gap: 10px; }
  .nav-logo { white-space: nowrap; font-size: 1rem; }
  .nav-links {
    width: 100%; gap: 16px;
    overflow-x: auto; -webkit-overflow-scrolling: touch;
    scrollbar-width: none;
  }
  .nav-links::-webkit-scrollbar { display: none; }
  .nav-links a { white-space: nowrap; }
}
"""


def _lang_switch(lang, alt_url):
    """EN/DE switcher.

    `alt_url` is the counterpart URL for the *same* page in the other language.
    If it cannot be computed (None), fall back to the other tree's root rather
    than emitting a broken link.
    """
    other = OTHER_LANG[lang]
    href = alt_url or url_for(other)
    items = []
    for code in LANGS:
        label = T(lang, f"lang_{code}")
        title = T(lang, f"lang_{code}_title")
        if code == lang:
            items.append(
                f'<span class="lang-opt active" aria-current="true" title="{escape(title)}">{escape(label)}</span>'
            )
        else:
            items.append(
                f'<a class="lang-opt" href="{href}" hreflang="{code}" lang="{code}" '
                f'title="{escape(title)}">{escape(label)}</a>'
            )
    return (
        f'<div class="lang-switch" role="group" aria-label="{escape(T(lang, "lang_switch_label"))}">'
        + '<span class="lang-sep">/</span>'.join(items)
        + "</div>"
    )


def _nav(active="", lang="en", alt_url=None):
    """Navigation bar HTML for one language tree."""
    def _cls(name):
        return ' class="active"' if active == name else ""
    gh = SVG_ICONS["github"]
    b = lang_base(lang)
    return f"""<nav class="navbar">
  <div class="container">
    <a href="{b}/" class="nav-logo">{BRAND}</a>
    <div class="nav-links">
      <a href="{b}/SKILLS/"{ _cls("skills")}>{escape(T(lang, "nav_skills"))}</a>
      <a href="{b}/getting-started/"{ _cls("getting-started")}>{escape(T(lang, "nav_getting_started"))}</a>
      <a href="{b}/guides/authoring/"{ _cls("guides")}>{escape(T(lang, "nav_guides"))}</a>
      <a href="{b}/reference/"{ _cls("reference")}>{escape(T(lang, "nav_reference"))}</a>
      <a href="{GITHUB_URL}" target="_blank" rel="noopener" class="gh-link">{gh} {escape(T(lang, "nav_github"))}</a>
      {_lang_switch(lang, alt_url)}
    </div>
  </div>
</nav>"""


def _footer(lang="en"):
    b = lang_base(lang)
    return f"""<footer class="footer">
  <div class="container footer-inner">
    <div class="footer-links">
      <a href="{GITHUB_URL}" target="_blank" rel="noopener">{escape(T(lang, "nav_github"))}</a>
      <span class="footer-sep">&middot;</span>
      <span>{escape(T(lang, "footer_license"))}</span>
      <span class="footer-sep">&middot;</span>
      <a href="{b}/llms.txt">llms.txt</a>
    </div>
    <div class="footer-credit">{escape(T(lang, "footer_built_by"))} <a href="https://github.com/borghei" target="_blank" rel="noopener">{AUTHOR}</a></div>
  </div>
</footer>"""


# Sentinel: derive the counterpart URL from `rel` automatically.
AUTO = object()


def page(title, description, rel, body, active="", breadcrumbs=None, jsonld=None,
         extra_js="", lang="en", alt_url=AUTO):
    """Wrap body content in a full HTML page.

    `rel` is the site-relative path of this page ("" / "SKILLS/" / "a/b.html").
    canonical is derived from `rel` in the current language; the counterpart in
    the other language is derived the same way unless `alt_url` overrides it
    (pass alt_url=None for pages that exist in one tree only, e.g. 404).
    """
    canonical = url_for(lang, rel)
    if alt_url is AUTO:
        alt_url = url_for(OTHER_LANG[lang], rel)
    bc_html = ""
    if breadcrumbs:
        parts = []
        for label, url in breadcrumbs:
            if url:
                parts.append(f'<a href="{url}">{escape(label)}</a>')
            else:
                parts.append(f"<span>{escape(label)}</span>")
        bc_html = f'<div class="breadcrumbs container">{"<span class=sep>/</span>".join(parts)}</div>'

    ld_tag = ""
    if jsonld:
        ld_tag = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>'

    js_tag = f"<script>{extra_js}</script>" if extra_js else ""

    # hreflang alternates. Only emitted when both counterparts are known.
    alt_tags = ""
    if alt_url:
        by_lang = {lang: canonical, OTHER_LANG[lang]: alt_url}
        alt_tags = "\n  ".join(
            f'<link rel="alternate" hreflang="{code}" href="{by_lang[code]}">' for code in LANGS
        )
        # x-default always points at the English tree.
        alt_tags += f'\n  <link rel="alternate" hreflang="x-default" href="{by_lang["en"]}">'

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description[:200])}">
  <link rel="canonical" href="{canonical}">
  {alt_tags}
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description[:200])}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="{OG_LOCALE[lang]}">
  {ld_tag}
  <style>{_css()}</style>
</head>
<body>
{_nav(active, lang, alt_url)}
{bc_html}
<main class="container">
{body}
</main>
{_footer(lang)}
{js_tag}
</body>
</html>
"""


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def pretty_name(slug):
    """Convert a-slug-name to A Slug Name."""
    return " ".join(w.capitalize() for w in slug.split("-"))


def domain_label(domain):
    m = DOMAIN_META.get(domain)
    return m["label"] if m else pretty_name(domain)


def ensure_dir(path):
    os.makedirs(path, exist_ok=True)


# Every path written during a run, so stale output can be pruned afterwards.
# Without this the generator is write-only: a skill deleted from the catalog
# keeps its page served forever. That is not cosmetic - a merged or retired
# skill would go on publishing superseded legal content under a live URL.
_WRITTEN_PATHS: set[str] = set()


def write_file(path, content):
    ensure_dir(os.path.dirname(path))
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    _WRITTEN_PATHS.add(os.path.realpath(path))
    return path


def prune_stale_pages(roots=("SKILLS", "de/SKILLS")):
    """Delete generated skill/area pages that this run did not write.

    Scoped deliberately to the catalog-driven subtrees. Static content pages,
    assets, css and js are never touched, so a partial run cannot wipe the site.
    """
    removed = []
    for root in roots:
        base = SITE_DIR / root
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*.html")):
            if os.path.realpath(path) not in _WRITTEN_PATHS:
                path.unlink()
                removed.append(str(path.relative_to(SITE_DIR)))
    # Clear out any directory left empty by the pruning (e.g. a retired area).
    for root in roots:
        base = SITE_DIR / root
        if not base.is_dir():
            continue
        for path in sorted(base.rglob("*"), reverse=True):
            if path.is_dir() and not any(path.iterdir()):
                path.rmdir()
                removed.append(f"{path.relative_to(SITE_DIR)}/ (leeres Verzeichnis)")
    return removed


def truncate(text, length=160):
    text = text.replace("\n", " ").strip()
    if len(text) <= length:
        return text
    return text[:length - 3].rsplit(" ", 1)[0] + "..."


# ---------------------------------------------------------------------------
# Page generators
# ---------------------------------------------------------------------------

def gen_skill_page(skill, catalog, all_skills_by_domain, lang="en"):
    """Generate an individual skill detail page."""
    name = skill["name"]
    domain = skill["domain"]
    desc = skill.get("description", "")
    tags = skill.get("tags", [])
    tools_count = skill.get("tools", 0)
    skill_path = skill.get("path", "")
    subdomain = skill.get("subdomain", "") or ""
    version = skill.get("version", "") or ""
    has_refs = skill.get("has_references", False)

    md_text = load_skill_md(skill_path)
    intro_md, sections = parse_skill_md(md_text)

    dl = domain_label(domain)
    pn = pretty_name(name)
    b = lang_base(lang)
    title = f"{pn} - {BRAND}"
    rel = f"SKILLS/{domain}/{name}.html"
    canonical = url_for(lang, rel)
    breadcrumbs = [
        (T(lang, "bc_home"), f"{b}/"),
        (T(lang, "bc_skills"), f"{b}/SKILLS/"),
        (dl, f"{b}/SKILLS/{domain}/"),
        (pn, None),
    ]

    jsonld = {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": pn,
        "description": desc,
        "applicationCategory": dl,
        "operatingSystem": "Any",
        "url": canonical,
        "author": {"@type": "Person", "name": AUTHOR},
        "inLanguage": "de",
    }

    # Badge bar
    badges = f'<span class="badge badge-domain">{escape(dl)}</span>'
    if subdomain:
        badges += f' <span class="badge badge-subdomain">{escape(pretty_name(subdomain))}</span>'
    if version:
        badges += f' <span class="badge badge-version">v{escape(version)}</span>'
    if tools_count:
        badges += f' <span class="badge badge-tools">{SVG_ICONS["tools"]} {escape(n_tools(lang, tools_count))}</span>'
    if has_refs:
        badges += f' <span class="badge badge-refs">{escape(T(lang, "badge_references"))}</span>'
    badge_bar = f'<div class="badge-bar">{badges}</div>'

    # Tag pills
    tags_html = "".join(f'<span class="tag">{escape(t)}</span>' for t in tags)
    if tags_html:
        tags_html = f'<div class="skill-meta" style="margin-bottom:24px">{tags_html}</div>'

    # Intro paragraph (description shown; intro_md skipped if just blank)
    sections_html = []

    # Render each parsed section. Body always stays German; the H2 label is
    # translated to English in the EN tree and kept German in the DE tree.
    for german_heading, body_md in sections:
        heading = translate_heading(german_heading, lang)
        body_html = md_to_html(body_md) if body_md else ""
        sections_html.append(
            f'<section><h2>{escape(heading)}</h2>{body_html}</section>'
        )

    # If no sections parsed (fallback), render the entire markdown body
    if not sections:
        body_html = md_to_html(md_text)
        sections_html.append(f'<section>{body_html}</section>')

    sections_block = "\n".join(sections_html)

    # Related skills (same domain, max 6)
    related = [s for s in all_skills_by_domain.get(domain, []) if s["name"] != name][:6]
    related_html = ""
    if related:
        cards = "".join(
            f'<a href="{b}/SKILLS/{s["domain"]}/{s["name"]}.html" class="skill-card" style="text-decoration:none">'
            f'<h3>{escape(pretty_name(s["name"]))}</h3>'
            f'<p>{escape(truncate(s.get("description", ""), 110))}</p></a>'
            for s in related
        )
        related_html = (
            f'<h2>{escape(T(lang, "related_skills_in", area=dl))}</h2>'
            f'<div class="related-grid">{cards}</div>'
        )

    # Source link
    ext = SVG_ICONS["external"]
    source_html = (
        f'<p style="margin-top:32px"><a href="{GITHUB_URL}/tree/main/{skill_path}" '
        f'target="_blank" rel="noopener" class="btn btn-secondary">'
        f'{escape(T(lang, "view_skill_md"))} {ext}</a></p>'
    )

    body = f"""
<article class="skill-detail">
  <div class="page-header">
    <h1 class="page-title">{escape(pn)}</h1>
    <p class="page-subtitle">{escape(desc)}</p>
    {badge_bar}
    {tags_html}
  </div>
  {sections_block}
  {related_html}
  {source_html}
</article>"""

    return page(title, desc, rel, body, active="skills", breadcrumbs=breadcrumbs,
                jsonld=jsonld, lang=lang)


def gen_domain_page(domain, skills, catalog, lang="en"):
    """Generate a domain (area) index page."""
    dl = domain_label(domain)
    dm = DOMAIN_META.get(domain, {})
    desc_short = dm.get("desc") or T(lang, "area_desc_fallback", area=dl)
    count = len(skills)

    b = lang_base(lang)
    title = f"{dl} - {BRAND}"
    description = T(lang, "area_description", n=count, area=dl, desc=desc_short)
    rel = f"SKILLS/{domain}/"
    breadcrumbs = [
        (T(lang, "bc_home"), f"{b}/"),
        (T(lang, "bc_skills"), f"{b}/SKILLS/"),
        (dl, None),
    ]

    search_icon = SVG_ICONS["search"]
    ph = escape(T(lang, "search_placeholder_area", area=dl))
    filter_html = f"""<div class="filter-bar">
  <div class="search-wrap">
    {search_icon}
    <input type="text" class="search-input" placeholder="{ph}" id="domain-search" onkeyup="filterCards()">
  </div>
</div>"""

    cards = []
    for s in sorted(skills, key=lambda x: x["name"]):
        tags = "".join(f'<span class="tag">{escape(t)}</span>' for t in s.get("tags", [])[:4])
        subdomain = s.get("subdomain", "")
        badges = f'<span class="badge badge-domain">{escape(dl)}</span>'
        if subdomain:
            badges += f' <span class="badge badge-subdomain">{escape(pretty_name(subdomain))}</span>'
        if s.get("has_references"):
            badges += f' <span class="badge badge-refs">{escape(T(lang, "badge_references"))}</span>'
        cards.append(
            f'<a href="{b}/SKILLS/{s["domain"]}/{s["name"]}.html" class="skill-card" '
            f'data-name="{escape(s["name"])}" data-tags="{escape(" ".join(s.get("tags", [])))}" style="text-decoration:none">'
            f'<h3>{escape(pretty_name(s["name"]))}</h3>'
            f'<p>{escape(truncate(s.get("description", ""), 130))}</p>'
            f'<div class="badge-bar">{badges}</div>'
            f'<div class="skill-meta">{tags}</div></a>'
        )

    search_js = """
function filterCards(){
  var q=document.getElementById('domain-search').value.toLowerCase();
  document.querySelectorAll('.skill-card').forEach(function(c){
    var n=c.getAttribute('data-name')||'';
    var t=c.getAttribute('data-tags')||'';
    var txt=c.textContent.toLowerCase();
    c.style.display=(n.includes(q)||t.includes(q)||txt.includes(q))?'':'none';
  });
}
"""

    body = f"""
<div class="page-header">
  <h1 class="page-title">{escape(dl)} <span class="count-badge">{escape(n_skills(lang, count))}</span></h1>
  <p class="page-subtitle">{escape(desc_short)}</p>
</div>
{filter_html}
<div class="skills-grid">
{"".join(cards)}
</div>"""

    return page(title, description, rel, body, active="skills", breadcrumbs=breadcrumbs,
                extra_js=search_js, lang=lang)


def gen_skills_index(catalog, all_skills_by_domain, lang="en"):
    """Generate the all-skills catalog page."""
    total = len(catalog["skills"])
    domain_count = len(catalog.get("domains", {}))
    b = lang_base(lang)
    title = T(lang, "skills_index_title", brand=BRAND)
    description = T(lang, "skills_index_description", total=total, areas=domain_count)
    rel = "SKILLS/"
    breadcrumbs = [(T(lang, "bc_home"), f"{b}/"), (T(lang, "bc_skills"), None)]

    domain_options = "".join(
        f'<option value="{d}">{escape(domain_label(d))}</option>'
        for d in sorted(all_skills_by_domain.keys())
    )

    search_icon = SVG_ICONS["search"]
    ph = escape(T(lang, "search_placeholder_all", n=total))
    filter_html = f"""<div class="filter-bar">
  <div class="search-wrap">
    {search_icon}
    <input type="text" class="search-input" placeholder="{ph}" id="skill-search" onkeyup="filterSkills()">
  </div>
  <select class="filter-select" id="domain-filter" onchange="filterSkills()">
    <option value="">{escape(T(lang, "filter_all_areas"))}</option>
    {domain_options}
  </select>
</div>"""

    # Domain summary cards
    domain_summary = []
    for d in sorted(all_skills_by_domain.keys()):
        dm = DOMAIN_META.get(d, {})
        dl_name = domain_label(d)
        cnt = len(all_skills_by_domain[d])
        examples = [s["name"] for s in all_skills_by_domain[d][:4]]
        pills = "".join(f'<span class="example-pill">{escape(pretty_name(e))}</span>' for e in examples)
        if cnt > len(examples):
            pills += f'<span class="example-pill">{escape(T(lang, "more_n", n=cnt - len(examples)))}</span>'
        domain_summary.append(
            f'<a href="{b}/SKILLS/{d}/" class="skill-card" style="text-decoration:none">'
            f'<h3>{escape(dl_name)}</h3>'
            f'<div class="badge-bar"><span class="badge badge-domain">{escape(n_skills(lang, cnt))}</span></div>'
            f'<p>{escape(dm.get("desc", ""))}</p>'
            f'<div class="example-pills">{pills}</div></a>'
        )

    # All skill cards
    cards = []
    for s in sorted(catalog["skills"], key=lambda x: x["name"]):
        tags = "".join(f'<span class="tag">{escape(t)}</span>' for t in s.get("tags", [])[:3])
        subdomain = s.get("subdomain", "")
        badges = f'<span class="badge badge-domain">{escape(domain_label(s["domain"]))}</span>'
        if subdomain:
            badges += f' <span class="badge badge-subdomain">{escape(pretty_name(subdomain))}</span>'
        if s.get("has_references"):
            badges += f' <span class="badge badge-refs">{escape(T(lang, "badge_references"))}</span>'
        cards.append(
            f'<a href="{b}/SKILLS/{s["domain"]}/{s["name"]}.html" class="skill-card" '
            f'data-name="{escape(s["name"])}" data-domain="{escape(s["domain"])}" '
            f'data-tags="{escape(" ".join(s.get("tags", [])))}" style="text-decoration:none">'
            f'<h3>{escape(pretty_name(s["name"]))}</h3>'
            f'<p>{escape(truncate(s.get("description", ""), 130))}</p>'
            f'<div class="badge-bar">{badges}</div>'
            f'<div class="skill-meta">{tags}</div></a>'
        )

    search_js = """
function filterSkills(){
  var q=(document.getElementById('skill-search').value||'').toLowerCase();
  var d=document.getElementById('domain-filter').value;
  document.querySelectorAll('#all-skills .skill-card').forEach(function(c){
    var name=c.getAttribute('data-name')||'';
    var dom=c.getAttribute('data-domain')||'';
    var tags=c.getAttribute('data-tags')||'';
    var txt=c.textContent.toLowerCase();
    var matchQ=!q||name.includes(q)||tags.includes(q)||txt.includes(q);
    var matchD=!d||dom===d;
    c.style.display=(matchQ&&matchD)?'':'none';
  });
}
"""

    body = f"""
<div class="page-header">
  <h1 class="page-title">{escape(T(lang, "skills_catalog_h1"))} <span class="count-badge">{escape(n_skills(lang, total))}</span></h1>
  <p class="page-subtitle">{escape(description)}</p>
</div>

<h2 class="section-heading">{escape(T(lang, "browse_by_area"))}</h2>
<div class="skills-grid" style="margin-bottom:48px">
{"".join(domain_summary)}
</div>

<h2 class="section-heading">{escape(T(lang, "all_skills_h"))}</h2>
{filter_html}
<div class="skills-grid" id="all-skills">
{"".join(cards)}
</div>"""

    return page(title, description, rel, body, active="skills", breadcrumbs=breadcrumbs,
                extra_js=search_js, lang=lang)


# ---------------------------------------------------------------------------
# Landing page
# ---------------------------------------------------------------------------

def gen_landing(catalog, all_skills_by_domain, lang="en"):
    """Generate the landing page (site/index.html, site/de/index.html)."""
    total = catalog.get("total_skills", len(catalog["skills"]))
    domain_count = len(catalog.get("domains", {}))
    b = lang_base(lang)

    title = T(lang, "landing_title", brand=BRAND)
    description = T(lang, "landing_description", areas=domain_count, total=total)

    # Top 12 domains by skill count for the landing grid
    sorted_domains = sorted(all_skills_by_domain.items(), key=lambda x: -len(x[1]))
    featured_cards = []
    for d, sk_list in sorted_domains[:12]:
        dl = domain_label(d)
        dm = DOMAIN_META.get(d, {})
        cnt = len(sk_list)
        featured_cards.append(
            f'<a href="{b}/SKILLS/{d}/" class="skill-card" style="text-decoration:none">'
            f'<h3>{escape(dl)}</h3>'
            f'<div class="badge-bar"><span class="badge badge-domain">{escape(n_skills(lang, cnt))}</span></div>'
            f'<p>{escape(dm.get("desc", ""))}</p></a>'
        )

    body = f"""
<section class="hero">
  <h1 class="hero-title">{escape(T(lang, "hero_title"))}</h1>
  <p class="hero-subtitle">{escape(T(lang, "hero_subtitle"))}</p>
  <div class="stat-row">
    <span class="stat"><strong>{domain_count}</strong> {escape(T(lang, "stat_areas"))}</span>
    <span class="stat"><strong>{total}</strong> {escape(T(lang, "stat_skills"))}</span>
    <span class="stat"><strong>{count_agents()}</strong> {escape(T(lang, "stat_agents"))}</span>
  </div>
  <div class="hero-actions">
    <a href="{b}/SKILLS/" class="btn btn-primary">{escape(T(lang, "btn_browse_skills"))}</a>
    <a href="{b}/getting-started/" class="btn btn-secondary">{escape(T(lang, "btn_getting_started"))}</a>
  </div>
</section>

<div class="disclaimer">
  <p>{T(lang, "disclaimer")}</p>
  <p style="margin-top:10px">{escape(T(lang, "german_content_note"))}</p>
</div>

<h2 class="section-heading">{escape(T(lang, "featured_areas"))}</h2>
<p style="color:var(--text-muted); max-width:720px; margin-bottom:20px;">{escape(T(lang, "featured_areas_note", areas=domain_count))}</p>
<div class="skills-grid">
{"".join(featured_cards)}
</div>

<p style="text-align:center; margin: 16px 0 60px;"><a href="{b}/SKILLS/" class="btn btn-secondary">{escape(T(lang, "view_all_areas", areas=domain_count))} {SVG_ICONS["arrow-right"]}</a></p>
"""

    return page(title, description, "", body, active="", lang=lang)


# ---------------------------------------------------------------------------
# Static content pages (getting-started / guides / reference / 404)
#
# The markdown bodies live in STRINGS so both trees go through the same
# lookup path as the chrome. Bodies that need live counts from skills.json
# carry {total} / {areas} placeholders; all other braces in these bodies are
# literal, so T() only formats when keyword arguments are supplied.
# ---------------------------------------------------------------------------

STRINGS["en"].update({
    "gs_body": """
Pick how you work:

- **[Installation](installation/)**: add the Claude Code marketplace, or clone the repo.
- **[Quick Start](quick-start/)**: one skill, from question to cited draft.
- **[Platforms](platforms/)**: Claude.ai, ChatGPT, Gemini and other assistants.

## What you get

- {total} skills in {areas} areas. Each area is a Claude Code plugin with its own researcher, drafter and reviewer subagents.
- Every skill first asks for the two or three facts that change the result (`Zuerst klären`), then works.
- Statutes linked to `gesetze-im-internet.de` and `EUR-Lex`.
- Case law the model could not confirm is marked `[unverifiziert – prüfen]`; invented citations are forbidden.

## Read first

Not legal advice. Every output is a draft for review by a licensed Rechtsanwalt (§ 43a BRAO). Send Mandatsdaten only through a § 203 StGB-compliant gateway, and verify case citations in Beck-Online, juris or openjur before you use them.
""",
    "install_body": f"""
## Claude Code (recommended)

```bash
/plugin marketplace add borghei/AI-Skills-German-Law
/plugin install arbeitsrecht@ai-skills-german-law
/plugin install mietrecht@ai-skills-german-law
```

Install the areas you work in, not all of them: Claude keeps every installed skill's description in context. Area names are the folder names under [`plugins/`]({GITHUB_URL}/tree/main/plugins). Then ask in plain language, or call a skill directly: `/arbeitsrecht:kuendigungs-pruefung`.

## Clone the repository

```bash
git clone {GITHUB_URL}.git
cd AI-Skills-German-Law
cat plugins/arbeitsrecht/skills/abmahnung/SKILL.md
```

## Copy one area into a project

```bash
mkdir -p your-project/.claude/skills your-project/.claude/agents
cp -r AI-Skills-German-Law/plugins/datenschutzrecht/skills/* your-project/.claude/skills/
cp AI-Skills-German-Law/plugins/datenschutzrecht/agents/*.md your-project/.claude/agents/
```

## Before real Mandate

Check the area in [`docs/VERIFICATION_STATUS.md`]({GITHUB_URL}/blob/main/docs/VERIFICATION_STATUS.md): most areas have not had an external case-law pass yet.
""",
    "platforms_body": """
The same `SKILL.md` runs everywhere. Only the way you load it differs.

## Claude Code

```bash
/plugin marketplace add borghei/AI-Skills-German-Law
/plugin install arbeitsrecht@ai-skills-german-law
```

Skills load on their own when a question fits. The area's subagents (`arbeitsrecht-researcher`, `-drafter`, `-reviewer`) are installed with it.

## Claude.ai (Projects)

1. Projects → New project, named after the skill (e.g. `Abmahnung`).
2. Paste everything below the `SKILL.md` frontmatter into the project instructions.
3. Describe the case in a new chat.

## Gemini (Gems) and ChatGPT (Custom GPTs)

Render a ready instruction block from a clone of the repo:

```bash
python3 scripts/route_provider.py --provider gemini --skill arbeitsrecht/skills/abmahnung
python3 scripts/route_provider.py --provider openai --skill arbeitsrecht/skills/abmahnung
```

This writes `plugins/arbeitsrecht/skills/abmahnung/providers/gemini.md` (or `openai.md`). Paste the block between the `BEGIN` and `END` markers into a new Gem or into the Instructions field of a GPT.

## Cursor, Cline, Aider and others

Reference the `SKILL.md` from your rules file, or paste its body into the system prompt.

Outputs are in German on every platform. That is intentional.
""",
    "qs_body": """
## 1. Install

```bash
/plugin marketplace add borghei/AI-Skills-German-Law
/plugin install arbeitsrecht@ai-skills-german-law
```

## 2. Ask

Describe the case in plain language, e.g. *"Ein Mitarbeiter kam dreimal zu spät. Ich will abmahnen."* Claude loads `abmahnung` on its own; `/arbeitsrecht:abmahnung` calls it directly.

## 3. Answer what decides the result

The skill first asks only for what changes the outcome:

- the concrete conduct, with date, place and witnesses
- the kind and weight of the breach
- earlier Abmahnungen for the same conduct

If you want a result straight away, say so: you get it, with its assumptions stated up front.

## 4. Check the draft

The output is a draft. Verify every citation marked `[unverifiziert – prüfen]` in Beck-Online or juris, then adapt it to your Mandat. Ask for changes in the same conversation.

Next: [Platforms](../platforms/) for other assistants, [Authoring](../../guides/authoring/) to write a skill.
""",
    "authoring_body": f"""
The full standard is [`docs/AUTHORING.md`]({GITHUB_URL}/blob/main/docs/AUTHORING.md); `scripts/validate.py` enforces it. This page is the short version.

## Layout

```
plugins/<area>/
├── .claude-plugin/plugin.json
├── agents/        researcher.md, drafter.md, reviewer.md
└── skills/<skill>/
    ├── SKILL.md
    └── test.md    fact pattern + assertions for scripts/eval.py
```

## Frontmatter

```yaml
---
name: kuendigungs-pruefung
description: "Prüft eine ordentliche oder fristlose Kündigung auf Wirksamkeit: KSchG, § 102 BetrVG, §§ 622, 626 BGB. Use when eine Kündigung geplant ist oder eine erhaltene Kündigung geprüft werden soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---
```

`name` equals the folder name. `description` has at most 300 characters: what the skill delivers with the norms that identify it, then "Use when" and the trigger in the user's words. Claude decides from this line alone whether to load the skill.

## Sections, in order

1. `## Zweck`: two to four sentences on what the skill catches.
2. `## Zuerst klären`: the two to four facts that change the result, each with its reason. Missing and decisive: ask. Otherwise assume a reasonable default and say so.
3. `## Ablauf`: the substantive check.
4. `## Ausgabeformat`: the exact shape of the deliverable.
5. `## Risiken / typische Fehler`
6. `## Quellen`

There is no sub-agent section. The agents describe themselves.

## Citations

- Statutes link to `gesetze-im-internet.de`, EU law to `EUR-Lex`.
- Case law without a checked source carries `[unverifiziert – prüfen]`.
- `[generiert]` (invented) citations never appear in client-facing output.

Binding rules: [`docs/CONVENTIONS.md`]({GITHUB_URL}/blob/main/docs/CONVENTIONS.md) and [`docs/references/zitierweise.md`]({GITHUB_URL}/blob/main/docs/references/zitierweise.md).

## Submit

Run `python3 scripts/validate.py` and `python3 scripts/eval.py --skill <area>/skills/<skill>`, then open a PR against `main`.
""",
    "bundles_body": """
Each area is one plugin and installs all its skills and its three subagents. Some matters cross areas; install the combination you need.

## Common combinations

- **M&A diligence**: `m-a-transaktionsrecht`, `gesellschaftsrecht`, `kartellrecht`, `arbeitsrecht`.
- **AI product launch**: `ki-vo-compliance`, `datenschutzrecht`, `dsa-dma`, `produktrecht`.
- **Compliance baseline**: `geldwaesche-aml-kyc`, `hinweisgeberschutz`, `lieferkettengesetz`, `csrd`.
- **Tech contract review**: `it-recht`, `datenschutzrecht`, `urheber-medienrecht`, `vertragsrecht`.
- **Workplace incident**: `arbeitsrecht`, `datenschutzrecht`, `strafrecht`.

## Install a combination in Claude Code

```bash
/plugin install m-a-transaktionsrecht@ai-skills-german-law
/plugin install gesellschaftsrecht@ai-skills-german-law
/plugin install kartellrecht@ai-skills-german-law
/plugin install arbeitsrecht@ai-skills-german-law
```

For fixed multi-skill sequences (e.g. a full Kündigung workflow), see `python3 scripts/orchestrate.py --list-chains`.
""",
    "custom_body": f"""
Every skill is a starting point. Adapt it to your Kanzlei, your house style or your Mandat.

## What to change

- **Form of address**: `Sie` by default; switch to `Du` if your culture allows it.
- **Templates**: replace any `Ausgabeformat` block with your letterhead and structure.
- **Citation density**: more Kommentar references for a court, fewer for a client letter.
- **Risk thresholds**: tighten or loosen `Risiken / typische Fehler`.

## Keep your changes when upstream updates

Fork the repo and keep your edits on a branch you rebase on `main`. In Claude Code, a skill in your project's `.claude/skills/<name>/` is loaded alongside the plugin, so a local copy with a different `name` can carry your house version.

## Your own sources

Add Kommentare and citation rules to `docs/references/zitierweise.md` in your fork ([current version]({GITHUB_URL}/blob/main/docs/references/zitierweise.md)).

## Providers

`provider_variants:` in the frontmatter controls which adapters `scripts/route_provider.py` renders. It does not change the skill text.
""",
    "orch_body": """
Each area ships three Claude Code subagents in `plugins/<area>/agents/`: a **researcher**, a **drafter** and a **reviewer**. They are ordinary subagent files with `name`, `description` and `tools` in the frontmatter, e.g. `arbeitsrecht-researcher`.

## Who does what

- **The skill drafts in the main conversation.** For most questions that is all that runs: the skill asks what decides the result, checks, and answers.
- **Researcher** (`Read, Grep, Glob, WebFetch, WebSearch`): finds and checks statutes, case law and Kommentar passages in a clean context, so source hunting does not flood the conversation. It returns a citation pack with every source classified.
- **Drafter** (`Read, Grep, Glob, Write`): writes a long deliverable (Schriftsatz, Gutachten, contract) from the facts and the citation pack.
- **Reviewer** (`Read, Grep, Glob, WebFetch`): checks a draft it did not write: deadlines, Formerfordernisse, citation markers, Berufsrecht. Because it is not anchored on the draft's reasoning, it catches what the author misses.

## How Claude picks an agent

Claude reads each agent's `description` and starts one when the task fits, for example *"Use proactively before drafting a Kündigung … when sources must be checked."* You can also ask for one by name: *"Lass den arbeitsrecht-reviewer über den Entwurf gehen."*

Agents never start other agents, and they run on your model.

## Other providers

Gemini and ChatGPT have no subagents. There the skill runs on its own; you can paste the reviewer's text into a second chat for an independent check.

## Customise

Edit `plugins/<area>/agents/*.md` in your fork. The format is in [`docs/AUTHORING.md`](https://github.com/borghei/AI-Skills-German-Law/blob/main/docs/AUTHORING.md).
""",
    "ref_body": f"""
The reference section points to the binding documentation that every skill in this repository follows.

## Source documents

- **[README.md]({GITHUB_URL}/blob/main/README.md)** — project overview and install.
- **[AUTHORING.md]({GITHUB_URL}/blob/main/docs/AUTHORING.md)** — the authoring standard for skills and agents, enforced by `scripts/validate.py`.
- **[CONVENTIONS.md]({GITHUB_URL}/blob/main/docs/CONVENTIONS.md)** — provider-neutral conventions every skill must follow (language, methodology, citation discipline).
- **[VERIFICATION_STATUS.md]({GITHUB_URL}/blob/main/docs/VERIFICATION_STATUS.md)** — current snapshot of which plugins have completed an external case-law verification pass.
- **[CHANGELOG.md]({GITHUB_URL}/blob/main/CHANGELOG.md)** — notable changes per release.
- **[QUICKSTART.md]({GITHUB_URL}/blob/main/docs/QUICKSTART.md)** — install and first run.
- **[CONTRIBUTING.md]({GITHUB_URL}/blob/main/CONTRIBUTING.md)** — how to add or fix a skill.

## Tooling and automation

Deterministic helpers that run without a model, plus the eval and verification harness:

- **[references/rechner.md]({GITHUB_URL}/blob/main/docs/references/rechner.md)** — deterministic legal calculators: Fristen (§§ 187-193 BGB), Verjährung (§§ 195-199 BGB), RVG and GKG fees, and Feiertage for all 16 Bundesländer.
- **[scripts/verify_citations.py]({GITHUB_URL}/blob/main/scripts/verify_citations.py)** — resolves `§`-anchors, ECLI and CELEX citations against gesetze-im-internet.de; offline-informational, `--strict` to gate.
- **[evals/]({GITHUB_URL}/blob/main/evals/README.md)** — behavioural, LLM-graded eval harness (promptfoo) generated from the per-skill `test.md` files.
- **[references/mcp-template.json]({GITHUB_URL}/blob/main/docs/references/mcp-template.json)** — live legal-data wiring via the NeuRIS (rechtsinformationen.bund.de) MCP server.

## Repository conventions (summary)

- **Outputs in German.** English terms only when established (e.g. "Letter of Intent") and explained on first use.
- **Default to Gutachtenstil** for memos and reasoned letters; **Urteilsstil** for briefs and short internal notes.
- **Anspruchsgrundlagenprüfung** in canonical order: Vertrag → c.i.c. → GoA → dinglich → Delikt → Bereicherung.
- **Statutory interpretation** applies all four classical methods plus constitution-conforming and EU-law-conforming interpretation.

## Citation states

Every case-law citation gets one of three markers:

| State | Meaning |
|---|---|
| (no marker, with URL) | Verified against an official source |
| `[unverifiziert – prüfen]` | Model knowledge, not externally confirmed — verify before reliance |
| `[generiert]` | Forbidden in client-facing output |

## Disclaimer

This is not legal advice. Skill output is a draft for review by a licensed Rechtsanwalt or Syndikusrechtsanwalt under § 43a BRAO and § 2 BORA.
""",
})

STRINGS["de"].update({
    "gs_body": """
Wählen Sie Ihren Einstieg:

- **[Installation](installation/)**: Marketplace in Claude Code einbinden oder das Repository klonen.
- **[Schnelleinstieg](quick-start/)**: ein Skill, von der Frage bis zum belegten Entwurf.
- **[Plattformen](platforms/)**: Claude.ai, ChatGPT, Gemini und weitere Assistenten.

## Was Sie erhalten

- {total} Skills in {areas} Rechtsgebieten. Jedes Rechtsgebiet ist ein Claude-Code-Plugin mit eigenen Subagenten für Recherche, Entwurf und Prüfung.
- Jeder Skill fragt zuerst nach den zwei oder drei Angaben, die das Ergebnis ändern (`Zuerst klären`), und arbeitet dann.
- Normzitate verlinkt auf `gesetze-im-internet.de` und `EUR-Lex`.
- Rechtsprechung, die das Modell nicht bestätigen konnte, ist mit `[unverifiziert – prüfen]` gekennzeichnet; erfundene Fundstellen sind unzulässig.

## Bitte zuerst lesen

Keine Rechtsberatung. Jede Ausgabe ist ein Entwurf zur Prüfung durch eine zugelassene Rechtsanwältin oder einen zugelassenen Rechtsanwalt (§ 43a BRAO). Mandatsdaten nur über ein § 203 StGB-konformes Gateway verarbeiten und Rechtsprechungsnachweise vor der Verwendung in Beck-Online, juris oder openjur prüfen.
""",
    "install_body": f"""
## Claude Code (empfohlen)

```bash
/plugin marketplace add borghei/AI-Skills-German-Law
/plugin install arbeitsrecht@ai-skills-german-law
/plugin install mietrecht@ai-skills-german-law
```

Installieren Sie die Rechtsgebiete, in denen Sie arbeiten, nicht alle: Claude hält die Beschreibung jedes installierten Skills im Kontext. Die Namen entsprechen den Ordnern unter [`plugins/`]({GITHUB_URL}/tree/main/plugins). Danach fragen Sie einfach, oder Sie rufen einen Skill direkt auf: `/arbeitsrecht:kuendigungs-pruefung`.

## Repository klonen

```bash
git clone {GITHUB_URL}.git
cd AI-Skills-German-Law
cat plugins/arbeitsrecht/skills/abmahnung/SKILL.md
```

## Ein Rechtsgebiet in ein Projekt kopieren

```bash
mkdir -p ihr-projekt/.claude/skills ihr-projekt/.claude/agents
cp -r AI-Skills-German-Law/plugins/datenschutzrecht/skills/* ihr-projekt/.claude/skills/
cp AI-Skills-German-Law/plugins/datenschutzrecht/agents/*.md ihr-projekt/.claude/agents/
```

## Vor dem ersten echten Mandat

Prüfen Sie das Rechtsgebiet in [`docs/VERIFICATION_STATUS.md`]({GITHUB_URL}/blob/main/docs/VERIFICATION_STATUS.md): Für die meisten Rechtsgebiete steht eine externe Prüfung der Rechtsprechungsnachweise noch aus.
""",
    "platforms_body": """
Dieselbe `SKILL.md` läuft überall. Unterschiedlich ist nur, wie Sie sie laden.

## Claude Code

```bash
/plugin marketplace add borghei/AI-Skills-German-Law
/plugin install arbeitsrecht@ai-skills-german-law
```

Skills laden sich selbst, wenn eine Frage passt. Die Subagenten des Rechtsgebiets (`arbeitsrecht-researcher`, `-drafter`, `-reviewer`) werden mit installiert.

## Claude.ai (Projects)

1. Projects → Neues Projekt, benannt nach dem Skill (z. B. `Abmahnung`).
2. Alles unterhalb des Frontmatters der `SKILL.md` in die Projektanweisungen einfügen.
3. Den Fall in einem neuen Chat schildern.

## Gemini (Gems) und ChatGPT (Custom GPTs)

Aus einem Klon des Repositorys einen fertigen Anweisungsblock erzeugen:

```bash
python3 scripts/route_provider.py --provider gemini --skill arbeitsrecht/skills/abmahnung
python3 scripts/route_provider.py --provider openai --skill arbeitsrecht/skills/abmahnung
```

Das schreibt `plugins/arbeitsrecht/skills/abmahnung/providers/gemini.md` (bzw. `openai.md`). Den Block zwischen den Markierungen `BEGIN` und `END` in ein neues Gem oder in das Feld "Instructions" eines GPT einfügen.

## Cursor, Cline, Aider und andere

Die `SKILL.md` aus der Regeldatei referenzieren oder ihren Inhalt in den System-Prompt einfügen.

Die Ausgaben sind auf jeder Plattform deutsch. Das ist beabsichtigt.
""",
    "qs_body": """
## 1. Installieren

```bash
/plugin marketplace add borghei/AI-Skills-German-Law
/plugin install arbeitsrecht@ai-skills-german-law
```

## 2. Fragen

Schildern Sie den Fall in eigenen Worten, etwa *"Ein Mitarbeiter kam dreimal zu spät. Ich will abmahnen."* Claude lädt `abmahnung` selbst; `/arbeitsrecht:abmahnung` ruft den Skill direkt auf.

## 3. Klären, was das Ergebnis bestimmt

Der Skill fragt zuerst nur nach dem, was das Ergebnis ändert:

- das konkrete Verhalten mit Datum, Ort und Zeugen
- Art und Gewicht der Pflichtverletzung
- frühere Abmahnungen wegen gleichartigen Verhaltens

Wer sofort ein Ergebnis will, sagt das: Es kommt, mit den Annahmen vorweg.

## 4. Entwurf prüfen

Die Ausgabe ist ein Entwurf. Prüfen Sie jede mit `[unverifiziert – prüfen]` gekennzeichnete Fundstelle in Beck-Online oder juris und passen Sie das Ergebnis an Ihr Mandat an. Änderungswünsche gehen im selben Gespräch.

Weiter: [Plattformen](../platforms/) für andere Assistenten, [Skills schreiben](../../guides/authoring/) für eigene Skills.
""",
    "authoring_body": f"""
Der vollständige Standard steht in [`docs/AUTHORING.md`]({GITHUB_URL}/blob/main/docs/AUTHORING.md); `scripts/validate.py` setzt ihn durch. Diese Seite ist die Kurzfassung.

## Aufbau

```
plugins/<rechtsgebiet>/
├── .claude-plugin/plugin.json
├── agents/        researcher.md, drafter.md, reviewer.md
└── skills/<skill>/
    ├── SKILL.md
    └── test.md    Sachverhalt + Prüfpunkte für scripts/eval.py
```

## Frontmatter

```yaml
---
name: kuendigungs-pruefung
description: "Prüft eine ordentliche oder fristlose Kündigung auf Wirksamkeit: KSchG, § 102 BetrVG, §§ 622, 626 BGB. Use when eine Kündigung geplant ist oder eine erhaltene Kündigung geprüft werden soll."
language: de
agents:
  researcher: ../../agents/researcher.md
  drafter: ../../agents/drafter.md
  reviewer: ../../agents/reviewer.md
provider_variants: [claude, gemini, openai]
test: ./test.md
---
```

`name` entspricht dem Ordnernamen. `description` hat höchstens 300 Zeichen: was der Skill liefert, mit den Normen, die ihn kennzeichnen, dann "Use when" und der Auslöser in den Worten der Nutzerin oder des Nutzers. Claude entscheidet allein anhand dieser Zeile, ob der Skill geladen wird.

## Abschnitte, in dieser Reihenfolge

1. `## Zweck`: zwei bis vier Sätze dazu, was der Skill abfängt.
2. `## Zuerst klären`: die zwei bis vier Angaben, die das Ergebnis ändern, jeweils mit Grund. Fehlt eine und ist sie entscheidend: nachfragen. Sonst einen vertretbaren Standard annehmen und nennen.
3. `## Ablauf`: die inhaltliche Prüfung.
4. `## Ausgabeformat`: die genaue Form des Arbeitsergebnisses.
5. `## Risiken / typische Fehler`
6. `## Quellen`

Einen Abschnitt zur Sub-Agent-Architektur gibt es nicht mehr. Die Agenten beschreiben sich selbst.

## Zitate

- Normen verlinkt auf `gesetze-im-internet.de`, Unionsrecht auf `EUR-Lex`.
- Rechtsprechung ohne geprüfte Quelle trägt `[unverifiziert – prüfen]`.
- `[generiert]` (erfundene) Fundstellen erscheinen nie in mandatsbezogenen Ausgaben.

Verbindlich: [`docs/CONVENTIONS.md`]({GITHUB_URL}/blob/main/docs/CONVENTIONS.md) und [`docs/references/zitierweise.md`]({GITHUB_URL}/blob/main/docs/references/zitierweise.md).

## Einreichen

`python3 scripts/validate.py` und `python3 scripts/eval.py --skill <rechtsgebiet>/skills/<skill>` ausführen, dann einen Pull Request gegen `main` öffnen.
""",
    "bundles_body": """
Jedes Rechtsgebiet ist ein Plugin und installiert alle seine Skills und seine drei Subagenten. Manche Mandate betreffen mehrere Rechtsgebiete; installieren Sie die passende Kombination.

## Häufige Kombinationen

- **M&A-Due-Diligence**: `m-a-transaktionsrecht`, `gesellschaftsrecht`, `kartellrecht`, `arbeitsrecht`.
- **Launch eines KI-Produkts**: `ki-vo-compliance`, `datenschutzrecht`, `dsa-dma`, `produktrecht`.
- **Compliance-Grundausstattung**: `geldwaesche-aml-kyc`, `hinweisgeberschutz`, `lieferkettengesetz`, `csrd`.
- **Prüfung von IT-Verträgen**: `it-recht`, `datenschutzrecht`, `urheber-medienrecht`, `vertragsrecht`.
- **Vorfall im Betrieb**: `arbeitsrecht`, `datenschutzrecht`, `strafrecht`.

## Kombination in Claude Code installieren

```bash
/plugin install m-a-transaktionsrecht@ai-skills-german-law
/plugin install gesellschaftsrecht@ai-skills-german-law
/plugin install kartellrecht@ai-skills-german-law
/plugin install arbeitsrecht@ai-skills-german-law
```

Für feste Abfolgen mehrerer Skills (etwa einen vollständigen Kündigungs-Workflow) siehe `python3 scripts/orchestrate.py --list-chains`.
""",
    "custom_body": f"""
Jeder Skill ist ein Ausgangspunkt. Passen Sie ihn an Ihre Kanzlei, Ihren Hausstil oder Ihr Mandat an.

## Was Sie ändern können

- **Anrede**: standardmäßig `Sie`; `Du`, wenn Ihre Kultur das trägt.
- **Vorlagen**: jeden `Ausgabeformat`-Block durch Ihren Briefkopf und Ihre Gliederung ersetzen.
- **Zitierdichte**: mehr Kommentarnachweise für das Gericht, weniger für das Mandantenschreiben.
- **Risikoschwellen**: `Risiken / typische Fehler` strenger oder großzügiger fassen.

## Änderungen bei Updates behalten

Forken Sie das Repository und halten Sie Ihre Änderungen auf einem Branch, den Sie auf `main` rebasen. In Claude Code wird ein Skill unter `.claude/skills/<name>/` Ihres Projekts neben dem Plugin geladen; eine lokale Kopie mit eigenem `name` kann also Ihre Hausfassung tragen.

## Eigene Quellen

Kommentare und Zitierregeln in `docs/references/zitierweise.md` Ihres Forks ergänzen ([aktuelle Fassung]({GITHUB_URL}/blob/main/docs/references/zitierweise.md)).

## Anbieter

`provider_variants:` im Frontmatter steuert, welche Adapter `scripts/route_provider.py` erzeugt. Der Skill-Text ändert sich dadurch nicht.
""",
    "orch_body": """
Jedes Rechtsgebiet bringt drei Claude-Code-Subagenten in `plugins/<rechtsgebiet>/agents/` mit: **Researcher**, **Drafter** und **Reviewer**. Es sind gewöhnliche Subagent-Dateien mit `name`, `description` und `tools` im Frontmatter, etwa `arbeitsrecht-researcher`.

## Wer was macht

- **Der Skill entwirft im Hauptgespräch.** Bei den meisten Fragen läuft nur er: Er fragt, was das Ergebnis bestimmt, prüft und antwortet.
- **Researcher** (`Read, Grep, Glob, WebFetch, WebSearch`): sucht und prüft Normen, Rechtsprechung und Kommentarstellen in einem eigenen Kontext, damit die Quellensuche das Gespräch nicht überflutet. Ergebnis ist eine Fundstellensammlung, jede Quelle klassifiziert.
- **Drafter** (`Read, Grep, Glob, Write`): schreibt ein umfangreiches Arbeitsergebnis (Schriftsatz, Gutachten, Vertrag) aus Sachverhalt und Fundstellen.
- **Reviewer** (`Read, Grep, Glob, WebFetch`): prüft einen Entwurf, den er nicht selbst geschrieben hat: Fristen, Formerfordernisse, Zitatmarker, Berufsrecht. Weil er nicht an der Argumentation des Entwurfs hängt, findet er, was der Verfasser übersieht.

## Wie Claude einen Agenten wählt

Claude liest die `description` jedes Agenten und startet ihn, wenn die Aufgabe passt, etwa *"Use proactively before drafting a Kündigung … when sources must be checked."* Sie können einen Agenten auch beim Namen nennen: *"Lass den arbeitsrecht-reviewer über den Entwurf gehen."*

Agenten starten keine weiteren Agenten und laufen auf Ihrem Modell.

## Andere Anbieter

Gemini und ChatGPT kennen keine Subagenten. Dort läuft der Skill allein; für eine unabhängige Prüfung können Sie den Reviewer-Text in einen zweiten Chat einfügen.

## Anpassen

`plugins/<rechtsgebiet>/agents/*.md` in Ihrem Fork bearbeiten. Das Format steht in [`docs/AUTHORING.md`](https://github.com/borghei/AI-Skills-German-Law/blob/main/docs/AUTHORING.md).
""",
    "ref_body": f"""
Die Referenz verweist auf die verbindliche Dokumentation, der jeder Skill dieses Repositorys folgt.

## Grundlagendokumente

- **[README.md]({GITHUB_URL}/blob/main/README.md)** — Projektüberblick und Installation.
- **[AUTHORING.md]({GITHUB_URL}/blob/main/docs/AUTHORING.md)** — Standard für Skills und Agenten, durchgesetzt von `scripts/validate.py`.
- **[CONVENTIONS.md]({GITHUB_URL}/blob/main/docs/CONVENTIONS.md)** — anbieterneutrale Konventionen, die jeder Skill einhalten muss (Sprache, Methodik, Zitierdisziplin).
- **[VERIFICATION_STATUS.md]({GITHUB_URL}/blob/main/docs/VERIFICATION_STATUS.md)** — aktueller Stand, für welche Plugins eine externe Prüfung der Rechtsprechungsnachweise abgeschlossen ist.
- **[CHANGELOG.md]({GITHUB_URL}/blob/main/CHANGELOG.md)** — wesentliche Änderungen je Release.
- **[QUICKSTART.md]({GITHUB_URL}/blob/main/docs/QUICKSTART.md)** — Installation und erster Durchlauf.
- **[CONTRIBUTING.md]({GITHUB_URL}/blob/main/CONTRIBUTING.md)** — wie Sie einen Skill ergänzen oder korrigieren.

## Werkzeuge und Automatisierung

Deterministische Helfer, die ohne Modell laufen, sowie die Eval- und Prüfumgebung:

- **[references/rechner.md]({GITHUB_URL}/blob/main/docs/references/rechner.md)** — deterministische Rechner: Fristen (§§ 187-193 BGB), Verjährung (§§ 195-199 BGB), RVG- und GKG-Gebühren sowie Feiertage aller 16 Bundesländer.
- **[scripts/verify_citations.py]({GITHUB_URL}/blob/main/scripts/verify_citations.py)** — löst `§`-Anker sowie ECLI- und CELEX-Fundstellen gegen gesetze-im-internet.de auf; standardmäßig nur informatorisch, mit `--strict` als Gate.
- **[evals/]({GITHUB_URL}/blob/main/evals/README.md)** — verhaltensbasierte, LLM-bewertete Eval-Umgebung (promptfoo), erzeugt aus den `test.md`-Dateien der einzelnen Skills.
- **[references/mcp-template.json]({GITHUB_URL}/blob/main/docs/references/mcp-template.json)** — Anbindung an Live-Rechtsdaten über den MCP-Server von NeuRIS (rechtsinformationen.bund.de).

## Konventionen des Repositorys (Kurzfassung)

- **Ausgaben auf Deutsch.** Englische Begriffe nur, soweit etabliert (z. B. "Letter of Intent"), und bei erster Verwendung erläutert.
- **Grundsätzlich Gutachtenstil** für Vermerke und begründete Schreiben; **Urteilsstil** für Schriftsätze und kurze interne Notizen.
- **Anspruchsgrundlagenprüfung** in der klassischen Reihenfolge: Vertrag → c.i.c. → GoA → dinglich → Delikt → Bereicherung.
- **Auslegung** nach allen vier klassischen Methoden zuzüglich verfassungs- und unionsrechtskonformer Auslegung.

## Zustände von Rechtsprechungsnachweisen

Jeder Rechtsprechungsnachweis erhält genau eine Kennzeichnung:

| Zustand | Bedeutung |
|---|---|
| (ohne Kennzeichnung, mit URL) | gegen eine amtliche Quelle geprüft |
| `[unverifiziert – prüfen]` | Modellwissen, nicht extern bestätigt — vor Verwendung prüfen |
| `[generiert]` | in mandatsbezogenen Ausgaben unzulässig |

## Hinweis

Dies ist keine Rechtsberatung. Skill-Ausgaben sind Entwürfe zur Prüfung durch eine zugelassene Rechtsanwältin oder einen zugelassenen Rechtsanwalt bzw. Syndikusrechtsanwalt nach § 43a BRAO und § 2 BORA.
""",
})

_assert_strings_parity()


def _content_page(title, subtitle, body_md, rel, active, breadcrumbs, lang="en"):
    """Wrap markdown body inside the standard content-page shell."""
    body_html = md_to_html(body_md)
    body = f"""
<article class="content-page">
  <div class="page-header">
    <h1 class="page-title">{escape(title)}</h1>
    <p class="page-subtitle">{escape(subtitle)}</p>
  </div>
  {body_html}
</article>"""
    return page(f"{title} - {BRAND}", subtitle, rel, body, active=active,
                breadcrumbs=breadcrumbs, lang=lang)


def _bc(lang, *trail):
    """Breadcrumb helper. `trail` is a sequence of (string-key-or-literal, rel|None)."""
    b = lang_base(lang)
    out = [(T(lang, "bc_home"), f"{b}/")]
    for key, rel in trail:
        label = T(lang, key) if key in STRINGS[lang] else key
        out.append((label, f"{b}/{rel}" if rel is not None else None))
    return out


def gen_getting_started_index(catalog, lang="en"):
    total = catalog.get("total_skills", len(catalog["skills"]))
    areas = len(catalog.get("domains", {}))
    return _content_page(
        T(lang, "gs_title"),
        T(lang, "gs_subtitle"),
        T(lang, "gs_body", total=total, areas=areas),
        "getting-started/",
        active="getting-started",
        breadcrumbs=_bc(lang, ("bc_getting_started", None)),
        lang=lang,
    )


def gen_installation(catalog=None, lang="en"):
    return _content_page(
        T(lang, "install_title"),
        T(lang, "install_subtitle"),
        T(lang, "install_body"),
        "getting-started/installation/",
        active="getting-started",
        breadcrumbs=_bc(lang, ("bc_getting_started", "getting-started/"),
                        (T(lang, "install_title"), None)),
        lang=lang,
    )


def gen_platforms(catalog=None, lang="en"):
    return _content_page(
        T(lang, "platforms_title"),
        T(lang, "platforms_subtitle"),
        T(lang, "platforms_body"),
        "getting-started/platforms/",
        active="getting-started",
        breadcrumbs=_bc(lang, ("bc_getting_started", "getting-started/"),
                        (T(lang, "platforms_title"), None)),
        lang=lang,
    )


def gen_quick_start(catalog=None, lang="en"):
    return _content_page(
        T(lang, "qs_title"),
        T(lang, "qs_subtitle"),
        T(lang, "qs_body"),
        "getting-started/quick-start/",
        active="getting-started",
        breadcrumbs=_bc(lang, ("bc_getting_started", "getting-started/"),
                        (T(lang, "qs_title"), None)),
        lang=lang,
    )


def gen_guide_authoring(catalog=None, lang="en"):
    return _content_page(
        T(lang, "authoring_title"),
        T(lang, "authoring_subtitle"),
        T(lang, "authoring_body"),
        "guides/authoring/",
        active="guides",
        breadcrumbs=_bc(lang, ("bc_guides", "guides/authoring/"),
                        (T(lang, "authoring_title"), None)),
        lang=lang,
    )


def gen_guide_bundles(catalog=None, lang="en"):
    return _content_page(
        T(lang, "bundles_title"),
        T(lang, "bundles_subtitle"),
        T(lang, "bundles_body"),
        "guides/bundles/",
        active="guides",
        breadcrumbs=_bc(lang, ("bc_guides", "guides/authoring/"),
                        (T(lang, "bundles_title"), None)),
        lang=lang,
    )


def gen_guide_customization(catalog=None, lang="en"):
    return _content_page(
        T(lang, "custom_title"),
        T(lang, "custom_subtitle"),
        T(lang, "custom_body"),
        "guides/customization/",
        active="guides",
        breadcrumbs=_bc(lang, ("bc_guides", "guides/authoring/"),
                        (T(lang, "custom_title"), None)),
        lang=lang,
    )


def gen_guide_orchestration(catalog=None, lang="en"):
    return _content_page(
        T(lang, "orch_title"),
        T(lang, "orch_subtitle"),
        T(lang, "orch_body"),
        "guides/orchestration/",
        active="guides",
        breadcrumbs=_bc(lang, ("bc_guides", "guides/authoring/"),
                        (T(lang, "orch_title"), None)),
        lang=lang,
    )


def gen_reference_index(catalog=None, lang="en"):
    return _content_page(
        T(lang, "ref_title"),
        T(lang, "ref_subtitle"),
        T(lang, "ref_body"),
        "reference/",
        active="reference",
        breadcrumbs=_bc(lang, ("bc_reference", None)),
        lang=lang,
    )


def gen_404(lang="en"):
    """GitHub Pages serves a single 404 for the whole site, so it is English
    and links into both trees."""
    b = lang_base(lang)
    other = OTHER_LANG[lang]
    body = f"""
<div class="page-header" style="text-align:center; padding:80px 0 40px;">
  <h1 class="page-title">{escape(T(lang, "p404_title"))}</h1>
  <p class="page-subtitle" style="margin: 0 auto;">{escape(T(lang, "p404_text"))}</p>
  <div style="margin-top: 28px;">
    <a href="{b}/" class="btn btn-primary">{escape(T(lang, "btn_go_home"))}</a>
    <a href="{b}/SKILLS/" class="btn btn-secondary">{escape(T(lang, "btn_browse_skills"))}</a>
    <a href="{url_for(other)}" class="btn btn-secondary" hreflang="{other}" lang="{other}">{escape(T(lang, "p404_other_tree"))}</a>
  </div>
</div>"""
    # alt_url=None: there is only one 404 page, so no counterpart exists.
    return page(T(lang, "p404_title"), T(lang, "p404_text"), "404.html", body,
                lang=lang, alt_url=None)


# ---------------------------------------------------------------------------
# Sitemap, robots.txt, llms.txt
# ---------------------------------------------------------------------------

def gen_sitemap(entries):
    """Generate one sitemap.xml covering both language trees.

    `entries` is a list of (site_relative_path, priority). Each entry produces
    one <url> per language, and every <url> carries xhtml:link alternates for
    both languages plus x-default (English).
    """
    urlset = ET.Element(
        "urlset",
        {
            "xmlns": "http://www.sitemaps.org/schemas/sitemap/0.9",
            "xmlns:xhtml": "http://www.w3.org/1999/xhtml",
        },
    )
    lastmod = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    for rel, priority in entries:
        by_lang = {code: url_for(code, rel) for code in LANGS}
        for code in LANGS:
            u = ET.SubElement(urlset, "url")
            ET.SubElement(u, "loc").text = by_lang[code]
            ET.SubElement(u, "lastmod").text = lastmod
            ET.SubElement(u, "priority").text = str(priority)
            for alt in LANGS:
                ET.SubElement(
                    u, "xhtml:link",
                    {"rel": "alternate", "hreflang": alt, "href": by_lang[alt]},
                )
            ET.SubElement(
                u, "xhtml:link",
                {"rel": "alternate", "hreflang": "x-default", "href": by_lang["en"]},
            )
    tree = ET.ElementTree(urlset)
    ET.indent(tree, space="  ")
    out = '<?xml version="1.0" encoding="UTF-8"?>\n'
    out += ET.tostring(urlset, encoding="unicode")
    return out


def gen_robots_txt():
    return f"""User-agent: *
Allow: /

Sitemap: {BASE_URL}/sitemap.xml
"""


def gen_llms_txt(catalog, lang="en"):
    """Generate llms.txt following the llms.txt convention, per language.

    Counts always come from skills.json — never hardcoded.
    """
    total = len(catalog["skills"])
    domains = catalog.get("domains", {})
    areas = len(domains)
    b = lang_base(lang)

    lines = [
        f"# {BRAND}",
        "",
        f"> {T(lang, 'llms_tagline', total=total, areas=areas)}",
        "",
        f"{T(lang, 'llms_website')}: {b}",
        f"{T(lang, 'llms_repository')}: {GITHUB_URL}",
        f"{T(lang, 'llms_license')}: {T(lang, 'footer_license')}",
        f"{T(lang, 'llms_author')}: {AUTHOR}",
        "",
        T(lang, "llms_h_what"),
        "",
        T(lang, "llms_what"),
        "",
        T(lang, "llms_h_lang"),
        "",
        T(lang, "llms_lang",
          en_url=url_for("en"), de_url=url_for("de"),
          en_llms=f"{lang_base('en')}/llms.txt", de_llms=f"{lang_base('de')}/llms.txt"),
        "",
        T(lang, "llms_h_how"),
        "",
        "```",
        f"git clone {GITHUB_URL}.git",
        "/plugin marketplace add borghei/AI-Skills-German-Law",
        "/plugin install arbeitsrecht@ai-skills-german-law",
        "/arbeitsrecht:abmahnung",
        "```",
        "",
        T(lang, "llms_h_areas"),
        "",
    ]

    for d in sorted(domains.keys()):
        info = domains[d]
        cnt = info.get("count", 0)
        lines.append(f"- {info.get('label', d)}: {n_skills(lang, cnt)} — {info.get('desc', '')}")

    lines += ["", T(lang, "llms_h_all"), ""]
    for s in sorted(catalog["skills"], key=lambda x: (x["domain"], x["name"])):
        lines.append(
            f"- [{pretty_name(s['name'])}]({b}/SKILLS/{s['domain']}/{s['name']}.html): "
            f"{truncate(s.get('description', ''), 140)}"
        )

    lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# Static asset preservation
# ---------------------------------------------------------------------------

def preserve_static_assets():
    """Ensure existing site/assets, site/css, site/js are preserved.

    The German-law repo already ships with a small hand-coded set of static
    assets (assets/header.svg, css/style.css, js/main.js). The generator only
    rewrites HTML — it does not touch these directories. This function is a
    no-op placeholder that prints what is preserved.
    """
    for sub in ("assets", "css", "js"):
        p = SITE_DIR / sub
        if p.exists():
            print(f"  preserving {p}")


# ---------------------------------------------------------------------------
# Main orchestration
# ---------------------------------------------------------------------------

def generate_full_site():
    """Generate the complete static site."""
    global DOMAIN_META
    catalog = load_catalog()
    DOMAIN_META = build_domain_meta(catalog)
    skills = catalog["skills"]

    # Group skills by domain
    by_domain = {}
    for s in skills:
        by_domain.setdefault(s["domain"], []).append(s)

    static_pages = [
        ("getting-started/", gen_getting_started_index, "0.7"),
        ("getting-started/installation/", gen_installation, "0.6"),
        ("getting-started/platforms/", gen_platforms, "0.6"),
        ("getting-started/quick-start/", gen_quick_start, "0.6"),
        ("guides/authoring/", gen_guide_authoring, "0.6"),
        ("guides/bundles/", gen_guide_bundles, "0.6"),
        ("guides/customization/", gen_guide_customization, "0.6"),
        ("guides/orchestration/", gen_guide_orchestration, "0.6"),
        ("reference/", gen_reference_index, "0.6"),
    ]

    # Site-relative paths, shared by both trees. Collected once from the EN
    # pass so the sitemap can emit both languages with hreflang alternates.
    sitemap_entries = []
    per_lang_counts = {}
    generated = 0

    for lang in LANGS:
        n = 0

        def emit(rel_dir_or_file, html, prio=None, is_dir=True):
            """Write one page and (once) record it for the sitemap."""
            nonlocal n
            rel_file = (rel_dir_or_file + "index.html") if is_dir else rel_dir_or_file
            write_file(str(out_path(lang, rel_file)), html)
            if prio is not None and lang == LANGS[0]:
                sitemap_entries.append((rel_dir_or_file, prio))
            n += 1

        # 1. Landing
        emit("", gen_landing(catalog, by_domain, lang), "1.0")

        # 2. Skills index
        emit("SKILLS/", gen_skills_index(catalog, by_domain, lang), "0.9")

        # 3. Area index pages
        for domain, domain_skills in sorted(by_domain.items()):
            emit(f"SKILLS/{domain}/", gen_domain_page(domain, domain_skills, catalog, lang), "0.8")

        # 4. Individual skill pages
        for s in skills:
            emit(
                f"SKILLS/{s['domain']}/{s['name']}.html",
                gen_skill_page(s, catalog, by_domain, lang),
                "0.7",
                is_dir=False,
            )

        # 5. Static content pages
        for rel, fn, prio in static_pages:
            emit(rel, fn(catalog, lang), prio)

        # 6. llms.txt per tree
        emit("llms.txt", gen_llms_txt(catalog, lang), None, is_dir=False)

        per_lang_counts[lang] = n
        generated += n

    # 7. Single-instance files at the root: 404 (GitHub Pages serves one),
    #    robots.txt, and the combined sitemap.
    write_file(str(SITE_DIR / "404.html"), gen_404("en"))
    generated += 1
    write_file(str(SITE_DIR / "sitemap.xml"), gen_sitemap(sitemap_entries))
    generated += 1
    write_file(str(SITE_DIR / "robots.txt"), gen_robots_txt())
    generated += 1

    pruned = prune_stale_pages()

    preserve_static_assets()

    counts = " / ".join(f"{lang}: {c}" for lang, c in per_lang_counts.items())
    print(f"\nGenerated {generated} files in {SITE_DIR}/")
    print(f"  - {len(LANGS)} language trees ({counts} files each tree)")
    for lang in LANGS:
        root = "site/" if lang == "en" else f"site/{LANG_DIR[lang]}/"
        print(f"    [{lang}] {root} — 1 landing, 1 skills index, "
              f"{len(by_domain)} area pages, {len(skills)} skill pages, "
              f"{len(static_pages)} content pages, llms.txt")
    print(f"  - 404.html, sitemap.xml (both trees + hreflang), robots.txt")

    if pruned:
        print(f"  - pruned {len(pruned)} stale page(s) no longer in the catalog:")
        for rel in pruned:
            print(f"      {rel}")

    if len(set(per_lang_counts.values())) != 1:
        raise SystemExit(f"Tree page counts differ: {per_lang_counts}")


def generate_single_skill(skill_name):
    """Generate a single skill page."""
    global DOMAIN_META
    catalog = load_catalog()
    DOMAIN_META = build_domain_meta(catalog)
    by_domain = {}
    for s in catalog["skills"]:
        by_domain.setdefault(s["domain"], []).append(s)

    matches = [s for s in catalog["skills"] if s["name"] == skill_name]
    if not matches:
        print(f"Error: skill '{skill_name}' not found in skills.json")
        sys.exit(1)

    for s in matches:
        for lang in LANGS:
            html = gen_skill_page(s, catalog, by_domain, lang)
            rel = f"SKILLS/{s['domain']}/{s['name']}.html"
            path = write_file(str(out_path(lang, rel)), html)
            print(f"Generated [{lang}] {path}")


def generate_single_domain(domain_name):
    """Generate pages for a single domain."""
    global DOMAIN_META
    catalog = load_catalog()
    DOMAIN_META = build_domain_meta(catalog)
    by_domain = {}
    for s in catalog["skills"]:
        by_domain.setdefault(s["domain"], []).append(s)

    if domain_name not in by_domain:
        print(f"Error: domain '{domain_name}' not found. Available: {', '.join(sorted(by_domain.keys()))}")
        sys.exit(1)

    domain_skills = by_domain[domain_name]

    for lang in LANGS:
        html = gen_domain_page(domain_name, domain_skills, catalog, lang)
        path = write_file(str(out_path(lang, f"SKILLS/{domain_name}/index.html")), html)
        print(f"Generated [{lang}] {path}")

        for s in domain_skills:
            html = gen_skill_page(s, catalog, by_domain, lang)
            path = write_file(str(out_path(lang, f"SKILLS/{s['domain']}/{s['name']}.html")), html)
            print(f"Generated [{lang}] {path}")

    print(f"\n{(len(domain_skills) + 1) * len(LANGS)} pages generated for "
          f"{domain_label(domain_name)} across {len(LANGS)} language trees")


def main():
    parser = argparse.ArgumentParser(description=f"Generate {BRAND} static site")
    parser.add_argument("--skill", help="Generate page for a single skill by name")
    parser.add_argument("--domain", help="Generate pages for a single domain")
    args = parser.parse_args()

    if args.skill:
        generate_single_skill(args.skill)
    elif args.domain:
        generate_single_domain(args.domain)
    else:
        generate_full_site()


if __name__ == "__main__":
    main()
