# CLAUDE.md — movie-review-creator

**Skill Name:** movie-review-creator  
**Tagline:** Autonomous film analysis → expert review → voiceover → complete review video  
**Current Phase:** Phase 4 — Testing & Validation  
**Status:** IMPLEMENTED (v4.0 — all 9 skill files written, knowledge_updater.py functional, research-first-reasoning meta-skill wired; pending live harness execution)

---

## Problem This Skill Solves

Most film review content is created manually: a human watches the film, forms opinions, writes a script, records a voiceover, and edits video footage together. This process takes hours and requires expertise across writing, film criticism, and video production. The `movie-review-creator` skill automates the entire pipeline — from film metadata ingestion to final review video — by orchestrating a sequence of specialist sub-agents that research the film, produce an expert-level written review, generate a natural-language voiceover script, extract scene stills for visual references, and assemble all assets into a publishable video artifact.

---

## Harness Flow Summary

```
User provides: film title (+ optional language preference)
│
├── Stage 1: sub-film-intake
│   └── Collect metadata, cast, synopsis, awards, box office, critical context
│
├── Stage 2: sub-scene-sampler
│   └── Extract key stills / timestamps for visual reference without full viewing
│
├── Stage 3: sub-expert-analysis
│   └── Apply 6 critical lenses (narrative, cinematography, acting, soundtrack,
│       themes, cultural context) — all claims cited to sources
│
├── Stage 4: sub-review-drafter
│   └── Write full expert review (1,500–2,500 words), score breakdown, verdict
│
├── Stage 5: sub-voiceover-generator
│   └── Adapt review into timed voiceover script (multi-language support)
│
├── Stage 6: sub-quality-reviewer
│   └── Validate factual accuracy, evidence citations, tone, timing, completeness
│
└── Stage 7 (main harness): Assemble final video package
    └── Write to: review.md, voiceover-script.md, video-assembly-brief.md
```

---

## Sub-Skills List

| File                                | Description                                                                                           |
| ----------------------------------- | ----------------------------------------------------------------------------------------------------- |
| `skills/sub-film-intake.md`         | Gather film metadata, synopsis, awards, box office, and critical reception from authoritative sources |
| `skills/sub-scene-sampler.md`       | Extract key scene stills / timestamps for visual reference; identify narrative turning points         |
| `skills/sub-expert-analysis.md`     | Apply six critical lenses to the film; produce structured evidence-backed analysis                    |
| `skills/sub-review-drafter.md`      | Draft full expert review with score breakdown, quotable verdicts, and audience targeting              |
| `skills/sub-voiceover-generator.md` | Convert written review into timed voiceover script with multi-language support                        |
| `skills/sub-quality-reviewer.md`    | Quality gate: factual check, citation verification, tone audit, timing validation                     |

---

## Tools Required

- `WebSearch` — search film databases (IMDb, Letterboxd, Rotten Tomatoes, Metacritic)
- `WebFetch` — scrape film pages, trailer pages, critical reviews, award pages
- `Read` — read SECOND-KNOWLEDGE-BRAIN.md and prior review drafts
- `Write` — write review.md, voiceover-script.md, video-assembly-brief.md
- `Bash` — run knowledge_updater.py; optionally invoke video assembly tools
- `Agent` — spawn parallel sub-agents for multi-lens analysis

---

## Knowledge Sources

- **Film databases:** IMDb (imdb.com), TMDb (themoviedb.org), Letterboxd
- **Critical aggregators:** Rotten Tomatoes, Metacritic, RogerEbert.com
- **Academic:** Journal of Film and Video, Cinema Journal, Screen (via Google Scholar)
- **Industry:** Box Office Mojo, The Numbers, Variety, IndieWire, The Hollywood Reporter
- **ArXiv categories:** cs.CV (computer vision for scene analysis), cs.MM (multimedia)

---

## Supporting Python Tools

| File                         | Purpose                                                                                                                                         |
| ---------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `tools/knowledge_updater.py` | crawl4ai pipeline: fetches latest film criticism papers, industry reports, and critical framework updates; appends to SECOND-KNOWLEDGE-BRAIN.md |

---

## Active Development Tasks

- [ ] Phase 0: Architecture defined (this file) ✓
- [ ] Phase 1: Implement sub-film-intake.md
- [ ] Phase 1: Implement sub-scene-sampler.md
- [ ] Phase 1: Implement sub-expert-analysis.md
- [ ] Phase 2: Implement sub-review-drafter.md
- [ ] Phase 2: Implement sub-voiceover-generator.md
- [ ] Phase 2: Implement sub-quality-reviewer.md
- [ ] Phase 2: Implement skills/main.md harness
- [ ] Phase 3: Implement tools/knowledge_updater.py
- [ ] Phase 4: Run tests/test-scenarios.md and validate all 5 scenarios
- [ ] Phase 5: Wire research-first-reasoning meta-skill into sub-expert-analysis

---

## Reference Files

- Full technical spec: `PROJECT-detail.md`
- Build roadmap: `PROJECT-DEVELOPMENT-PHASE-TRACKING.md`
- Domain knowledge: `SECOND-KNOWLEDGE-BRAIN.md`
- Test cases: `tests/test-scenarios.md`
alysis
  └── lens per agent → Skill("research-first-reasoning") → PASS/FAIL → lens accepted/rejected

sub-quality-reviewer (Step 2: Citation Audit)
  └── sample 2 lenses → Skill("research-first-reasoning") → evidence tier check
  └── FAIL → CITATION_ERROR with specific uncited/mismatched claims
  └── PASS_WITH_WARNINGS → proceed with weak evidence noted
  └── PASS → evidence tier check ✓

sub-scene-sampler (Step 4: Scene Still Collection)
  └── primary: filmgrab.com, screenmusings.org, movie-screencaps.com
  └── fallback: WebSearch Google Images for missing scenes


---

## Reference Files

- Full technical spec: `PROJECT-detail.md`
- Build roadmap: `PROJECT-DEVELOPMENT-PHASE-TRACKING.md`
- Domain knowledge: `SECOND-KNOWLEDGE-BRAIN.md`
- Test cases: `tests/test-scenarios.md`
