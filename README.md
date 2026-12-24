<div align="center">

**English** | [Bahasa Indonesia](README.id.md)

<h1>talkingheadreel</h1>

<p><b>34 talking-head edit styles. One catalog. A blueprint for every style.<br>Hand this repo to your AI agent and let it do the edit.</b></p>

<p>Styles, motion, and effects for vertical 720×1280 video.<br>Each style comes with a written blueprint, a visual example, and, for nine of them, a render script that runs as-is.</p>

[![Stars](https://img.shields.io/github/stars/FiluFafayo/talkingheadreel?style=flat&color=C2452D)](https://github.com/FiluFafayo/talkingheadreel/stargazers)
[![Forks](https://img.shields.io/github/forks/FiluFafayo/talkingheadreel?style=flat&color=black)](https://github.com/FiluFafayo/talkingheadreel/forks)
[![Styles](https://img.shields.io/badge/styles-34-black?style=flat)](#the-catalog)
[![Blueprints](https://img.shields.io/badge/blueprints-34-C2452D?style=flat)](blueprints/README.md)
[![Python](https://img.shields.io/badge/python-3-black?style=flat&logo=python&logoColor=white)](requirements.txt)
[![FFmpeg](https://img.shields.io/badge/ffmpeg-required-black?style=flat&logo=ffmpeg&logoColor=white)](#requirements)
[![Agent skill](https://img.shields.io/badge/agent-SKILL.md-black?style=flat)](SKILL.md)

<img src="KATALOG-RAPI-small.gif" width="100%" alt="Grid of 34 vertical talking-head edit styles, numbered 01 to 34, every cell moving, with a black bar and white number on top of each cell.">

<sub>Styles 01–34. The number labels stay as they are: black bar, white text.</sub>

</div>

## Give it to your agent

This repo is built for other agents to use, not as an archive. Tell yours:

```text
use https://github.com/FiluFafayo/talkingheadreel
edit this video with style 34
```

The agent reads [`SKILL.md`](SKILL.md), picks the number from the catalog, opens that style's blueprint in [`blueprints/`](blueprints/README.md), renders, and checks the result before handing it back. The blueprints spell out enough that another agent can execute them on its own. It may even do a better job.

## What you get

| | |
|---|---|
| **34 styles, one house style** | Every number shares the same fonts, the same brand orange `#C2452D`, the same safe areas and easing. Mix styles across segments and the video still reads as one piece. |
| **Blueprints, not guesswork** | Each style documents its visual world, layout, positions and sizes, text and fonts, the order of animation and movement, timing, easing, assets, audio, and what not to do. Where something is not specified yet, the blueprint says so instead of inventing it. |
| **A visual example per style** | [`examples/`](examples/README.md) holds a GIF for all 34 styles, so the agent compares its render against the example instead of eyeballing from memory. |
| **Scripts that actually run** | Nine render scripts in [`code/`](code/), tested from a clean clone, with the assets and fonts included in the repo. |
| **A check before delivery** | Output has to pass a gate: the file changed, the audio is not quiet, no long silence, no black frames, vertical 9:16. Defects get caught by the machine, not by your eyes. |

## The catalog

Styles are numbered 01–34, one system. The full index is in [`CATALOG.md`](CATALOG.md), the blueprints in [`blueprints/`](blueprints/README.md), and the examples in [`examples/`](examples/README.md).

Styles 17–24 and 34 ship with render scripts. The rest are implemented by the agent from their blueprints.

## Run it yourself

```bash
git clone https://github.com/FiluFafayo/talkingheadreel
cd talkingheadreel
pip install -r requirements.txt
python3 code/style-34.py
```

Renders land in `output/`. Available scripts:

| Style | Script | Inputs in repo |
|---|---|---|
| 17 | `code/style-17.py` | `assets/style-17-people/`, `fonts/` |
| 18 | `code/style-18.py` | `assets/style-18/`, `fonts/` |
| 19 | `code/style-19.py` | `assets/style-19/`, `fonts/` |
| 20 | `code/style-20.py` | `assets/speaker-frames/`, `fonts/` |
| 21 | `code/style-21.py` | `assets/figure-masks/`, `fonts/` |
| 22 | `code/style-22.py` | `assets/speaker-frames/`, `fonts/` |
| 23 | `code/style-23.py` | `assets/figure-masks/`, `fonts/` |
| 24 | `code/style-24.py` | `assets/speaker-frames/`, `fonts/` |
| 34 | `code/style-34.py` | `assets/style-34-frames/`, `assets/icons/`, `fonts/` |

## Requirements

| Tool | Used for |
|---|---|
| Python 3, Pillow, NumPy | Every render script |
| FFmpeg | Extracting video frames and checking output |

Fonts are included in `fonts/`: Overused Grotesk, Libre Caslon Condensed BoldItalic, Neue Soviet.

## Repo layout

```text
SKILL.md        where an agent starts: reading order, picking a style, rendering, the delivery gate
CATALOG.md      index of the 34 styles
blueprints/     one blueprint file per style
examples/       one visual example per style
code/           render scripts that run as-is
assets/         frames, masks, icons, supporting video
fonts/          house fonts
style.md        house rules: color, type, safe areas, motion
AGENTS.md       working rules for agents
```

## Attribution

The animated icons come from Flaticon's free tier and need a Magnific credit when a render is published. See [`ATTRIBUTION.md`](ATTRIBUTION.md).
