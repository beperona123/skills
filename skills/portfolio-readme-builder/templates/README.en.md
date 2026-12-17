<!-- GUIDE: delete every "GUIDE" comment before delivering. Replace each {{PLACEHOLDER}} with real text and check every fact. Structure and rules: references/skeleton.md and references/identity.md. Keep the same sections as the Portuguese file. -->
<div align="center">

![{{NAME}}]({{MEDIA}}/banner.jpg)

**{{TAGLINE}}**

[Português](README.md) | **English**

<!-- GUIDE: technologies and platforms = accent 1 (engine with logo); meta = accent 2 (no logo). No badge for helper tooling or content counts. Colors from references/identity.md / palette.json. -->
![{{ENGINE}}](https://img.shields.io/badge/{{ENGINE}}-{{VERSION_OR_TEXT}}-{{ACCENT_1}}?style=flat-square&logo={{ICON_SLUG}}&logoColor={{ACCENT_1}}&labelColor={{BACKGROUND}})
![{{LANGUAGE}}](https://img.shields.io/badge/{{LANGUAGE}}-language-{{ACCENT_1}}?style=flat-square&labelColor={{BACKGROUND}})
![{{PLATFORM_1}}](https://img.shields.io/badge/platform-{{PLATFORM_1}}-{{ACCENT_1}}?style=flat-square&labelColor={{BACKGROUND}})
![Genre](https://img.shields.io/badge/genre-{{GENRE}}-{{ACCENT_2}}?style=flat-square&labelColor={{BACKGROUND}})
![Players](https://img.shields.io/badge/players-{{PLAYERS}}-{{ACCENT_2}}?style=flat-square&labelColor={{BACKGROUND}})

[**{{MAIN_ACTION}}**]({{MAIN_LINK}}) · [Architecture](#architecture) · [Technical decisions](#technical-decisions) · [Documentation](#documentation)

</div>

## Table of contents

- [About the game](#about-the-game)
- [Gallery](#gallery)
- [Main systems](#main-systems)
- [How to play](#how-to-play)
- [Architecture](#architecture)
- [Technical decisions](#technical-decisions)
- [Exploring the code](#exploring-the-code)
- [Documentation](#documentation)

## About the game

**{{NAME}}** is {{WHAT_IT_IS: genre, players, engine and language, where it is published (code or link)}}. {{PREMISE}}

{{ORIGIN_AND_CONTEXT: studio, partners with link, course, deadline; the author's role, in the author's voice}}

## Gallery

<!-- GUIDE: images only, no captions. Check that no frame shows outdated HUD text. -->
<div align="center">

<img src="{{MEDIA}}/{{GIF}}" width="100%" alt="{{ALT_GIF}}">

<img src="{{MEDIA}}/01-{{NAME_1}}.jpg" width="49%" alt="{{ALT_1}}"> <img src="{{MEDIA}}/02-{{NAME_2}}.jpg" width="49%" alt="{{ALT_2}}">
<img src="{{MEDIA}}/03-{{NAME_3}}.jpg" width="49%" alt="{{ALT_3}}"> <img src="{{MEDIA}}/04-{{NAME_4}}.jpg" width="49%" alt="{{ALT_4}}">

</div>

## Main systems

<!-- GUIDE: 6 to 9 items, one sentence each, key term in bold, no file/class/ID names and no counts. Items of the same kind go under one category with a sublist. -->
- **{{SYSTEM}}:** {{ONE_SENTENCE}}
- **{{CATEGORY}}:** {{ONE_SENTENCE}}
  - {{ITEM_1}}
  - {{ITEM_2}}

## How to play

{{WHERE_TO_PLAY, PLATFORMS AND USUAL CONTROLS (do not list keys if multiplatform)}}

{{POSSIBLE ACTIONS IN ONE SENTENCE}}

## Architecture

{{ONE_SENTENCE_ON_HOW_THE_ENGINE_STRUCTURES_THE_PROJECT}}

### Game loop

<!-- GUIDE: one paragraph with the cycle the player repeats (e.g. context -> mission -> goal -> puzzle -> enemies -> complete), in order, no code names. Then the animated SVG made by scripts/make_loop_svg.py (PT/EN, dark/light). If there is a fail/defeat state, say precisely what rolls back and what does not. -->
{{LOOP_PARAGRAPH}}

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/media/gameloop-en-dark.svg">
  <img src="docs/media/gameloop-en-light.svg" alt="{{LOOP_ALT_TEXT}}" width="100%">
</picture>

</div>

{{WHAT_HAPPENS_WHEN_THE_PLAYER_FAILS}}

### How the systems talk to each other

<!-- GUIDE: 3 sources pointing at a core of 3 to 5 systems; short labels, no code names. -->
```mermaid
flowchart TB
    {{SOURCE_A}}["{{LABEL}}"]
    subgraph CORE["{{CORE}}"]
        direction LR
        {{NODE_1}}["{{LABEL}}"]
    end
    {{SOURCE_A}} -->|"{{ACTION}}"| {{NODE_1}}
```

## Technical decisions

<!-- GUIDE: 5 to 7 bullets, one sentence each, idea in bold, plain language. -->
- **{{DECISION}}:** {{ONE_SENTENCE}}

## Exploring the code

{{SAY_THE_REPOSITORY_IS_FOR_READING_THE_CODE_AND_DOES_NOT_OPEN_IN_THE_EDITOR_IF_ASSETS_ARE_MISSING; DOCUMENTATION_ENTRY_POINT; HOW_TO_SEE_THE_GAME_RUNNING}}

## Documentation

{{1_TO_2_SENTENCES_ON_HOW_THE_DOCS_WERE_MADE (AI/MCP, helper scripts) AND WHERE THEY LIVE}}

| Document | Description |
| --- | --- |
| [{{FILE}}]({{PATH}}) | {{PLAIN_LANGUAGE_DESCRIPTION}} |

{{WHAT_THE_AUTOMATED_TEST_GUARANTEES_AS_THE_CODE_ACTUALLY_DOES}}

---

<div align="center">

{{SHORT_CLOSING_MESSAGE}}

*{{NON_AFFILIATION_LINE_IF_THIRD_PARTY_TRADEMARK}}*

</div>

<!-- TODO({{AUTHOR}}): add the "License" section once the LICENSE file is defined. -->
