<p align="center">
  <img src="https://img.icons8.com/fluency/96/clapperboard.png" alt="movie-review-creator" width="96"/>
</p>

<h1 align="center">🎬 movie-review-creator</h1>

<p align="center">
  <strong>Autonomous film analysis → expert review → voiceover script → video assembly brief</strong>
  <br/>
  A multi-agent AI harness that produces publication-ready film criticism from a single film title.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-implemented-2ea44f" alt="Status: Implemented"/>
  <img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT"/>
  <img src="https://img.shields.io/badge/phase-testing%20%26%20validation-yellow" alt="Phase: Testing & Validation"/>
</p>

---

## Overview

`movie-review-creator` automates the entire pipeline of film review content creation. Give it a film title, and it produces three publishable artifacts via a chain of specialist AI sub-agents with quality gates at every transition:

| Artifact | Description |
|---|---|
| **`review.md`** | Expert-level written review (1,500–2,500 words) with 6-lens analysis, score breakdown, and quotable verdict |
| **`voiceover-script.md`** | Timed narration script with tone cues, pause markers, and multi-language support |
| **`video-assembly-brief.md`** | Scene reference list, shot suggestions, and timing guide for video editors |

### What normally takes a professional critic 8–20 hours → one harness invocation.

---

## The Problem

Creating a quality film review video requires expertise across five disciplines: film research, critical analysis, compelling prose, voiceover direction, and video production. Most content creators either spend hours per film or publish shallow reviews. This skill compresses the entire pipeline into minutes — with full citation traceability.

---

## How It Works

The harness orchestrates **7 stages** through specialist sub-agents, with quality gates enforced between each stage:

```
┌─────────────────────────────────────────────────────────────────┐
│                      movie-review-creator                       │
│                                                                 │
│  INPUT: "Review Parasite (2019)"                                │
│         [language] [format] [focus_lens]                        │
│                                                                 │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Stage 1: Film Intake ─── sub-film-intake               │   │
│  │  IMDb · TMDb · Rotten Tomatoes · Metacritic · Awards   │   │
│  │  Output: film_metadata.json (10 fields)                 │   │
│  │  ◉ QG1: All 10 fields populated                         │   │
│  └─────────────────────────────────────────────────────────┘   │
│                              │                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Stage 2: Scene Sampling ─── sub-scene-sampler          │   │
│  │  Trailers · Frame grabs · Narrative function labeling  │   │
│  │  Output: scene_reference_list.md (≥8 scenes)            │   │
│  │  ◉ QG2: ≥8 scenes with narrative functions              │   │
│  └─────────────────────────────────────────────────────────┘   │
│                              │                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Stage 3: Expert Analysis ─── sub-expert-analysis       │   │
│  │  6 parallel lens agents (narrative, cinematography,    │   │
│  │  acting, soundtrack, themes, cultural context)         │   │
│  │  ◉ Evidence enforced by research-first-reasoning       │   │
│  │  Output: analysis_report.md (≥12 citations)             │   │
│  │  ◉ QG3: 6 lenses · ≥12 citations · no weak claims      │   │
│  └─────────────────────────────────────────────────────────┘   │
│                              │                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Stage 4: Review Drafting ─── sub-review-drafter        │   │
│  │  Hook → analysis body → score breakdown → verdict      │   │
│  │  3 A/B title variants for creators                     │   │
│  │  Output: review_draft.md                                │   │
│  │  ◉ QG4: 1,500–2,500 words · verdict present            │   │
│  └─────────────────────────────────────────────────────────┘   │
│                              │                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Stage 5: Voiceover ─── sub-voiceover-generator         │   │
│  │  Prose adaptation · Timestamping · Tone cues           │   │
│  │  Multi-language (EN, VI, JA, KO, ES, FR)               │   │
│  │  Output: voiceover-script.md                            │   │
│  │  ◉ QG5: 8–15 min duration · timestamps every 60s       │   │
│  └─────────────────────────────────────────────────────────┘   │
│                              │                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Stage 6: Quality Review ─── sub-quality-reviewer       │   │
│  │  Fact-check (5 spot-checks) · Citation audit           │   │
│  │  Evidence tier check via research-first-reasoning      │   │
│  │  Tone & structure audit · Timing verification          │   │
│  │  ◉ QG6: PASS (or route back, max 2 retry cycles)       │   │
│  └─────────────────────────────────────────────────────────┘   │
│                              │                                  │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │ Stage 7: Final Assembly                                │   │
│  │  → review.md            (final written review)          │   │
│  │  → voiceover-script.md  (final narration script)        │   │
│  │  → video-assembly-brief.md (shot list + timing guide)   │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

### Quality Gates

| Gate | Trigger | Criteria | Max Retries |
|---|---|---|---|
| QG1: Metadata | After Stage 1 | 10/10 fields populated | 1 |
| QG2: Scenes | After Stage 2 | ≥8 scenes (min 5 fallback) | 1 |
| QG3: Analysis | After Stage 3 | 6 lenses, ≥12 citations | 1 per lens |
| QG4: Review | After Stage 4 | Word count in range, verdict present | 1 |
| QG5: Voiceover | After Stage 5 | Timing in range, timestamps present | 1 |
| QG6: Final QA | After Stage 6 | PASS on factual, citation, timing | 2 total |

---

## Sub-Skills

| Skill | File | Purpose |
|---|---|---|
| **sub-film-intake** | `skills/sub-film-intake.md` | Collect metadata from IMDb, TMDb, RT, Metacritic, awards, and box office |
| **sub-scene-sampler** | `skills/sub-scene-sampler.md` | Identify key scenes, narrative functions, and still images (with Google Images fallback) |
| **sub-expert-analysis** | `skills/sub-expert-analysis.md` | Apply 6 critical lenses via parallel agents with evidence enforcement |
| **sub-review-drafter** | `skills/sub-review-drafter.md` | Write expert review with score breakdown and 3 A/B title variants |
| **sub-voiceover-generator** | `skills/sub-voiceover-generator.md` | Convert review to timed script (supports 6 languages) |
| **sub-quality-reviewer** | `skills/sub-quality-reviewer.md` | Final QA — fact-check, citation audit, tone check, timing validation |
| **research-first-reasoning** | `skills/research-first-reasoning.md` | Meta-skill — evidence hierarchy enforcement per lens |

---

## Usage

```bash
# Full standard review (English, long-form)
/movie-review-creator "Parasite (2019)"

# Specify language and format
/movie-review-creator "Spirited Away (2001)" --language "English,Vietnamese"

# User-specified lens focus (blog-only, no voiceover)
/movie-review-creator "2001: A Space Odyssey (1968)" --lens "cinematography" --format blog-only

# Short-form for TikTok/Reels
/movie-review-creator "Everything Everywhere All at Once (2022)" --format short-form
```

### Parameters

| Parameter | Type | Default | Options |
|---|---|---|---|
| `film_title` | required | — | Any film title |
| `release_year` | optional | auto-detect | e.g. `2019` |
| `target_language` | optional | English | English, Vietnamese, Japanese, Korean, Spanish, French |
| `format` | optional | standard | `standard`, `short-form`, `blog-only` |
| `lens` | optional | all 6 | `narrative`, `cinematography`, `acting`, `soundtrack`, `themes`, `cultural` |

---

## Knowledge Pipeline

The project maintains a **domain knowledge base** (`SECOND-KNOWLEDGE-BRAIN.md`) that grows automatically via `tools/knowledge_updater.py`:

- **ArXiv crawler** — pulls latest papers on film analysis, NLP, scene recognition, and voiceover generation
- **RSS feeds** — ingests from RogerEbert.com, IndieWire, Variety
- **Relevance scoring** — keyword-match + recency filter (threshold: 0.55)
- **Deduplication** — SHA256 hash of URLs prevents duplicates
- **Schedule** — weekly cron (see `tools/cron-setup.md`)

**Seeded content:** 10 research papers + 10 authoritative data sources covering analytical frameworks, rating systems, voiceover standards, and state-of-the-art tools.

---

## Project Structure

```
movie-review-creator/
├── CLAUDE.md                         # Skill identity & harness flow summary
├── PROJECT-detail.md                 # Full technical specification
├── PROJECT-DEVELOPMENT-PHASE-TRACKING.md  # Build roadmap & status
├── SECOND-KNOWLEDGE-BRAIN.md         # Domain knowledge base
├── README.md                         # This file
├── idea.txt                          # Original concept
├── skills/
│   ├── main.md                       # Harness entry point (7-stage orchestrator)
│   ├── sub-film-intake.md            # Stage 1: Film metadata collection
│   ├── sub-scene-sampler.md          # Stage 2: Scene identification
│   ├── sub-expert-analysis.md        # Stage 3: 6-lens critical analysis
│   ├── sub-review-drafter.md         # Stage 4: Review drafting
│   ├── sub-voiceover-generator.md    # Stage 5: Voiceover script generation
│   ├── sub-quality-reviewer.md       # Stage 6: Quality assurance gate
│   └── research-first-reasoning.md   # Meta-skill: evidence enforcement
├── tools/
│   ├── knowledge_updater.py          # Automated knowledge base updater
│   ├── cron-setup.md                 # Cron schedule documentation
│   └── .knowledge_hashes.json        # Deduplication store (auto-created)
└── tests/
    └── test-scenarios.md             # 5 scenario-based test cases
```

---

## Test Scenarios

| # | Scenario | Input | Key Assertion |
|---|---|---|---|
| 1 | Classic film (high metadata) | `"The Godfather (1972)"` | All 10 metadata fields, ≥15 citations |
| 2 | Obscure arthouse (low metadata) | `"Jeanne Dielman... (1975)"` | Graceful degradation, ≥7/10 fields |
| 3 | Multi-language output | `"Spirited Away (2001)"` — EN+VI | Bilingual script, independent timing |
| 4 | Single-lens, blog-only | `"2001: A Space Odyssey (1968)"` — cinematography | Expanded lens, no voiceover |
| 5 | Short-form TikTok | `"Everything Everywhere All at Once (2022)"` — short-form | 300–500 words, 55–75 sec script |

---

## Build Status

| Phase | Status | Details |
|---|---|---|
| Phase 0: Architecture | ✅ Complete | All meta-docs written |
| Phase 1: Core Sub-Skills | ✅ Complete | 3 skill files fully specified |
| Phase 2: Main Harness + Quality Gates | ✅ Complete | 4 skill files + harness entry point |
| Phase 3: Knowledge Brain Pipeline | ✅ Complete | knowledge_updater.py + cron docs |
| Phase 4: Testing & Validation | ⏳ Pending | Scenarios documented; live execution needed |
| Phase 5: Cross-Skill Integration | ✅ Complete | research-first-reasoning wired everywhere |

---

## License

MIT

---

<p align="center">
  <sub>Built with ❤️ by <a href="https://github.com/dungnotnull">dungnotnull</a> and Claude</sub>
</p>
