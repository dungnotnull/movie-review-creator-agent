# PROJECT-detail.md — movie-review-creator

## Executive Summary

`movie-review-creator` is a fully autonomous multi-agent harness that accepts a film title as input and produces three publishable artifacts: a complete expert-level written review (`review.md`), a timed voiceover script (`voiceover-script.md`), and a video assembly brief (`video-assembly-brief.md`). The skill mirrors the workflow of a professional film critic — researching, analyzing, writing, voice-directing, and packaging — but executes it autonomously through a chain of specialist sub-agents with quality gates enforced at every transition.

---

## Problem Statement

Film review content creation is labor-intensive and multi-disciplinary. A skilled film reviewer must:
1. Research the film's production context, director filmography, and critical reception
2. Apply systematic analytical frameworks (narrative structure, mise-en-scène, acting performance, soundtrack design, thematic depth)
3. Write an engaging, authoritative review that balances accessibility and expertise
4. Adapt the review into a natural-language voiceover script with timing cues
5. Coordinate video asset selection and assembly

This pipeline takes a professional reviewer 8–20 hours per film. The `movie-review-creator` skill compresses this into a single harness invocation, producing publication-ready output in minutes — with full citation traceability.

---

## Target Users & Use Cases

| User | Trigger | Skill Output |
|------|---------|-------------|
| Film review YouTuber | "Review Parasite (2019) for my channel" | Review + voiceover script + video brief |
| Film criticism blog | "Write an expert review of The Godfather" | 2,000-word review with score breakdown |
| Social media content creator | "Quick review of Dune Part Two for TikTok" | Condensed review + short-form voiceover script |
| Film studies educator | "Analyze the cinematography of 2001: A Space Odyssey" | Focused analytical review on specified lens |
| Multilingual content platform | "Review Spirited Away in English and Japanese" | Dual-language voiceover scripts |

---

## Harness Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    movie-review-creator (main)                  │
│                                                                 │
│  INPUT: film_title, [language], [focus_lens], [format]         │
│                                                                 │
│  Stage 1 ──► sub-film-intake                                   │
│              └─ IMDb / TMDb / Letterboxd / awards / box office  │
│              └─ Output: film_metadata.json                      │
│                                                                 │
│  Stage 2 ──► sub-scene-sampler                                 │
│              └─ Identify key scenes, turning points, stills     │
│              └─ Output: scene_reference_list.md                 │
│                                                                 │
│  Stage 3 ──► sub-expert-analysis (multi-agent parallel)        │
│              ├─ Lens A: Narrative Structure & Screenplay        │
│              ├─ Lens B: Cinematography & Visual Design          │
│              ├─ Lens C: Acting & Performance Direction          │
│              ├─ Lens D: Soundtrack & Sound Design               │
│              ├─ Lens E: Themes & Subtext                        │
│              └─ Lens F: Cultural & Historical Context           │
│              └─ Output: analysis_report.md                      │
│                                                                 │
│  Stage 4 ──► sub-review-drafter                                │
│              └─ Synthesize analysis into expert review          │
│              └─ Score breakdown + quotable verdict              │
│              └─ Output: review_draft.md                         │
│                                                                 │
│  Stage 5 ──► sub-voiceover-generator                           │
│              └─ Convert review to timed voiceover script        │
│              └─ Multi-language support (optional)               │
│              └─ Output: voiceover-script.md                     │
│                                                                 │
│  Stage 6 ──► sub-quality-reviewer (QUALITY GATE)              │
│              └─ Fact-check, citation audit, tone check, timing  │
│              └─ Returns: PASS / FAIL + revision list            │
│                                                                 │
│  Stage 7 ──► Assemble final package                            │
│              ├─ review.md (final)                               │
│              ├─ voiceover-script.md (final)                     │
│              └─ video-assembly-brief.md                         │
└─────────────────────────────────────────────────────────────────┘
```

---

## Full Sub-Skill Catalog

### sub-film-intake
- **Purpose:** Collect comprehensive film metadata from authoritative sources
- **Inputs:** `film_title`, optional `release_year`
- **Outputs:** `film_metadata.json` — title, year, director, cast, synopsis, runtime, genre, ratings (IMDb/RT/Metacritic), awards, box office, production notes
- **Tools:** WebSearch, WebFetch
- **Quality Gate:** All 10 metadata fields populated; ratings sourced from at least 2 aggregators

### sub-scene-sampler
- **Purpose:** Identify cinematically significant scenes for visual and analytical reference
- **Inputs:** `film_metadata.json`
- **Outputs:** `scene_reference_list.md` — timestamped scene list with narrative function labels (inciting incident, midpoint, climax, denouement), visual motif tags, and still image URLs where available
- **Tools:** WebSearch, WebFetch (trailer pages, review sites, frame grab databases)
- **Quality Gate:** Minimum 8 key scenes identified; each labeled with narrative function

### sub-expert-analysis
- **Purpose:** Apply six critical lenses to produce structured, evidence-backed film analysis
- **Inputs:** `film_metadata.json`, `scene_reference_list.md`
- **Outputs:** `analysis_report.md` — six sections, each 300–500 words, each citing at minimum 2 external sources
- **Tools:** WebSearch, WebFetch, Read (SECOND-KNOWLEDGE-BRAIN.md), Agent (parallel lens sub-agents)
- **Quality Gate:** All 6 lenses completed; minimum 12 citations total; no unsupported superlatives

### sub-review-drafter
- **Purpose:** Synthesize the analysis report into a publication-ready expert review
- **Inputs:** `film_metadata.json`, `analysis_report.md`
- **Outputs:** `review_draft.md` — structured review: hook, synopsis (spoiler-free), body analysis, score breakdown (0–10 per lens), overall verdict, audience recommendation
- **Tools:** Read, Write
- **Quality Gate:** 1,500–2,500 words; score breakdown complete; verdict is specific and quotable

### sub-voiceover-generator
- **Purpose:** Adapt the written review into a natural, timed voiceover script
- **Inputs:** `review_draft.md`, optional `target_language`
- **Outputs:** `voiceover-script.md` — segmented script with timestamps, tone cues, pause markers, and speaking-rate guidance (words/min)
- **Tools:** Read, Write
- **Quality Gate:** Total duration 8–15 minutes (for standard review); all timestamps present; tone cues at every major transition

### sub-quality-reviewer
- **Purpose:** Final quality gate — verify all claims, citations, timing, and tone before delivery
- **Inputs:** `review_draft.md`, `voiceover-script.md`, `analysis_report.md`, `film_metadata.json`
- **Outputs:** Quality report: PASS or FAIL with itemized revision list
- **Tools:** Read, WebFetch (spot-check up to 5 citations)
- **Quality Gate:** Zero factual errors; zero uncited claims; voiceover timing within spec; overall verdict is present

---

## Skill File Format Specification

All skill files use standard Claude skill frontmatter:

```yaml
---
name: movie-review-creator  # or sub-skill name
description: One-line summary for /help and skill picker
---
```

Required sections in every skill file:
- `## Role & Persona`
- `## Workflow (Harness Flow)` — numbered steps
- `## Tools`
- `## Output Format`
- `## Quality Gates`

---

## E2E Execution Flow

```
1. User invokes: /movie-review-creator "Parasite (2019)"
2. main.md: Parse film_title = "Parasite", release_year = "2019"
3. Invoke sub-film-intake → film_metadata.json
   3a. GATE: all 10 fields present → PASS or retry with alternate sources
4. Invoke sub-scene-sampler → scene_reference_list.md
   4a. GATE: ≥8 scenes identified → PASS
5. Invoke sub-expert-analysis (6 parallel lens agents) → analysis_report.md
   5a. GATE: 6 lenses complete, ≥12 citations → PASS
6. Invoke sub-review-drafter → review_draft.md
   6a. GATE: 1,500–2,500 words, score breakdown present → PASS
7. Invoke sub-voiceover-generator → voiceover-script.md
   7a. GATE: timing 8–15 min, all timestamps present → PASS
8. Invoke sub-quality-reviewer → quality report
   8a. GATE: PASS → proceed to step 9
   8b. GATE: FAIL → return to failing stage (max 2 retry cycles)
9. Assemble: finalize review.md, voiceover-script.md, video-assembly-brief.md
10. Present final output summary to user
```

**Error Handling:**
- If WebSearch/WebFetch unavailable → fall back to SECOND-KNOWLEDGE-BRAIN.md and signal limitation
- If film not found → request user clarification (alternate title, release year)
- If quality gate fails twice → deliver best-effort output with explicit limitation notice

---

## SECOND-KNOWLEDGE-BRAIN Integration

- **Sources:** Journal of Film and Video, Cinema Journal, Screen, RogerEbert.com, Sight & Sound
- **Crawl config:** Weekly; ArXiv cs.CV for scene analysis papers; Google Scholar for film criticism
- **Append format:** Title | Authors | Year | Venue | URL | Relevance note
- **Trigger:** `tools/knowledge_updater.py` — run weekly via cron

---

## Supporting Tools Spec

### `tools/knowledge_updater.py`
- **Inputs:** domain keyword list (film criticism, cinematography, narrative analysis, etc.)
- **Outputs:** Appends new entries to `SECOND-KNOWLEDGE-BRAIN.md`
- **Sources:** ArXiv (cs.CV, cs.MM), Semantic Scholar, Google Scholar, RogerEbert.com RSS, Sight & Sound
- **Schedule:** Weekly cron
- **Deduplication:** DOI/URL hash check before append

---

## Quality Gates Definition

| Gate | Location | Must Pass Before |
|------|---------|-----------------|
| Metadata completeness | After Stage 1 | Scene sampling begins |
| Scene coverage | After Stage 2 | Expert analysis begins |
| Analysis evidence | After Stage 3 | Review drafting begins |
| Review length + structure | After Stage 4 | Voiceover generation begins |
| Voiceover timing | After Stage 5 | Quality review begins |
| Final quality gate | After Stage 6 | Final assembly begins |

---

## Test Scenarios

See `tests/test-scenarios.md` for 5 full scenario tests covering:
1. Classic film (high metadata availability)
2. Obscure arthouse film (low metadata availability)
3. Multi-language output request
4. User-specified analysis lens
5. Short-form TikTok format request

---

## Key Design Decisions

1. **Multi-agent parallel analysis:** Six critical lenses run in parallel sub-agents to reduce latency and allow independent depth per lens.
2. **Scene sampling without full viewing:** The skill uses scene stills, trailers, and frame grab databases to reference visual elements without requiring full film playback in the agent context.
3. **Multi-language voiceover:** Voiceover scripts support target language specification to serve multilingual content creators.
4. **Tiered output formats:** Standard (YouTube long-form), short-form (TikTok/Reels), and blog-only (no voiceover) are supported via format parameter.
5. **Quality gate retry cap:** Maximum 2 retry cycles per gate to prevent infinite loops; best-effort output delivered with explicit limitation notice on cap hit.
6. **research-first-reasoning wiring:** sub-expert-analysis invokes the meta-skill as a citation enforcement engine on every lens before accepting its output.
