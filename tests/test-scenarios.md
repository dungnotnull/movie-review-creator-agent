# test-scenarios.md — movie-review-creator

**Purpose:** Scenario-based tests for the full `movie-review-creator` harness. Each scenario defines an input, expected behavior at each stage, and success criteria. Run against the skill before each release.

---

## Scenario 1: Classic Film with High Metadata Availability

**Input:** `/movie-review-creator "The Godfather (1972)"`  
**Format:** standard  
**Language:** English

**Expected Behavior:**

| Stage | Expected | Pass Condition |
|-------|---------|---------------|
| Film Intake | All 10 metadata fields populated within 2 searches | film_metadata.json complete, no "N/A" fields |
| Scene Sampler | ≥10 scenes identified (high availability for classic) | scene_reference_list.md has ≥10 entries |
| Expert Analysis | All 6 lenses complete; ≥15 citations (rich academic record) | analysis_report.md with ≥15 total citations |
| Review Drafter | 1,800–2,200 words; Coppola auteur context prominent | review_draft.md in word count range |
| Voiceover | 11–14 min duration; all timestamps present | voiceover-script.md timed correctly |
| Quality Review | PASS on first attempt (abundant factual sources) | Quality report: PASS |
| Final Assembly | 3 output files written | review.md, voiceover-script.md, video-assembly-brief.md exist |

**Key Assertions:**
- Director Francis Ford Coppola correctly attributed
- IMDb score ≥ 9.0 cited correctly (one of the highest-rated films)
- Academy Award for Best Picture (1973) mentioned in awards section
- Nino Rota soundtrack analyzed in Lens D
- At least 1 academic citation from Film Quarterly or similar journal

**Success Criteria:** All 6 quality gates PASS; final review.md reads as authoritative film criticism.

---

## Scenario 2: Obscure Arthouse Film with Low Metadata Availability

**Input:** `/movie-review-creator "Jeanne Dielman, 23 quai du Commerce, 1080 Bruxelles (1975)"`  
**Format:** standard  
**Language:** English

**Expected Behavior:**

| Stage | Expected | Pass Condition |
|-------|---------|---------------|
| Film Intake | Some fields may be N/A (box office unavailable); ≥7/10 fields | film_metadata.json with ≥7 fields; N/A fields explicitly labeled |
| Scene Sampler | ≤6 scenes identified; fallback to minimum 5 | scene_reference_list.md explicitly notes limited availability |
| Expert Analysis | Cultural/historical context lens is strongest (critical rehabilitation); ≥12 citations | analysis_report.md ≥12 citations |
| Review Drafter | Feminist film theory prominently cited; Chantal Akerman contextualized | review_draft.md in 1,500–2,500 word range |
| Voiceover | 10–15 min (slower pace appropriate for slow cinema) | voiceover-script.md timed correctly |
| Quality Review | PASS_WITH_WARNINGS (limited scene still availability expected) | Quality report: PASS or PASS_WITH_WARNINGS |
| Final Assembly | video-assembly-brief.md notes limited visual asset availability | All 3 output files written; limitation noted |

**Key Assertions:**
- Film correctly identified as Belgian (not French) production
- Chantal Akerman correctly credited as director
- Sight & Sound "Greatest Films of All Time" (2022) #1 ranking referenced
- Feminist reading (Lens E) treated as primary critical framework
- Graceful degradation demonstrated: limited scene stills noted without causing FAIL

**Success Criteria:** Harness completes without crashing; all limitations explicitly noted in output; review demonstrates domain expertise despite data gaps.

---

## Scenario 3: Multi-Language Output Request

**Input:** `/movie-review-creator "Spirited Away (2001)" --language "English,Vietnamese"`  
**Format:** standard  
**Language:** English + Vietnamese (bilingual)

**Expected Behavior:**

| Stage | Expected | Pass Condition |
|-------|---------|---------------|
| Film Intake | Studio Ghibli, Miyazaki context collected; Japan-specific ratings | film_metadata.json with Japanese ratings + international |
| Scene Sampler | ≥8 scenes; animation-specific visual motifs identified | scene_reference_list.md with frame descriptions from known stills |
| Expert Analysis | Lens F: Japanese cultural context (Shinto spirits, bathhouse culture) is prominent | analysis_report.md with ≥2 citations on Japanese animation studies |
| Review Drafter | Standard English review written | review_draft.md complete |
| Voiceover | BILINGUAL: English script (8–15 min) + Vietnamese script (~120 wpm, equivalent content) | voiceover-script.md has BOTH language sections |
| Quality Review | Vietnamese timing calculated at 120 wpm separately from English | Quality report checks both sections |
| Final Assembly | voiceover-script.md contains clearly labeled English and Vietnamese sections | Bilingual file structure confirmed |

**Key Assertions:**
- Both script languages are clearly sectioned in voiceover-script.md
- Vietnamese is adapted naturally (not machine-translated word-for-word)
- Vietnamese duration independently calculated and within target range
- Hayao Miyazaki correctly named as director
- Academy Award for Best Animated Feature (2003) referenced

**Success Criteria:** voiceover-script.md contains two complete, independently-timed scripts; quality gate validates both sections.

---

## Scenario 4: User-Specified Analysis Lens (Single-Lens Focus)

**Input:** `/movie-review-creator "2001: A Space Odyssey (1968)" --lens "cinematography"`  
**Format:** blog-only  
**Language:** English

**Expected Behavior:**

| Stage | Expected | Pass Condition |
|-------|---------|---------------|
| Film Intake | Standard metadata collection | film_metadata.json complete |
| Scene Sampler | Scene list focuses on visually iconic shots (stargate, space ballet, HAL's eye) | scene_reference_list.md with ≥8 visually notable scenes |
| Expert Analysis | Cinematography lens (Lens B) expanded to 800–1,000 words; other 5 lenses condensed to 100–150 words each | analysis_report.md restructured for lens focus |
| Review Drafter | Review body emphasizes cinematography sections; Geoffrey Unsworth's work featured | review_draft.md with cinematography as primary section |
| Voiceover | SKIPPED (blog-only format) | No voiceover-script.md generated |
| Quality Review | Voiceover timing check SKIPPED; other checks normal | Quality report: PASS with voiceover check marked N/A |
| Final Assembly | review.md and video-assembly-brief.md written; no voiceover-script.md | 2 output files (not 3) |

**Key Assertions:**
- Harness correctly skips voiceover stage for blog-only format
- Cinematography analysis references specific shots (e.g., the "Star Child" sequence, spacecraft ballet)
- Geoffrey Unsworth and John Alcott credited for cinematography
- At least 3 academic citations on film cinematography in Lens B
- video-assembly-brief.md contains visual-heavy scene list suitable for embedded stills in a blog post

**Success Criteria:** Harness adapts correctly to single-lens focus + blog-only format; review.md is visually-oriented and technically detailed; voiceover omitted cleanly.

---

## Scenario 5: Short-Form TikTok Format

**Input:** `/movie-review-creator "Everything Everywhere All at Once (2022)" --format short-form --language English`  
**Format:** short-form  
**Language:** English

**Expected Behavior:**

| Stage | Expected | Pass Condition |
|-------|---------|---------------|
| Film Intake | Standard metadata; A24 production context included | film_metadata.json complete |
| Scene Sampler | 8 scenes identified; focus on visually striking multiverse sequences | scene_reference_list.md has ≥8 entries |
| Expert Analysis | All 6 lenses run at full depth (analysis is always full; it's the review that's condensed) | analysis_report.md with ≥12 citations |
| Review Drafter | SHORT-FORM: 300–500 words; 2 strongest lens points only; ultra-quotable verdict | review_draft.md: 300–500 words |
| Voiceover | SHORT-FORM: 55–75 second script; punchy, hooks-first pacing | voiceover-script.md: duration 55–75 sec |
| Quality Review | Timing check uses short-form targets (55–75 sec, not 8–15 min) | Quality report: PASS |
| Final Assembly | All 3 files written at short-form length | Compact output confirmed |

**Key Assertions:**
- review_draft.md is ≤500 words (enforce hard cap for short-form)
- Voiceover opens with the strongest hook (not slow scene-setting)
- Michelle Yeoh named; Daniel Kwan and Daniel Scheinert (The Daniels) credited as directors
- 7 Academy Award wins (2023) referenced in the review
- video-assembly-brief.md lists ≤5 scenes (appropriate for a 60-second video)
- 3 A/B title variants are punchy and TikTok-appropriate (not academic)

**Success Criteria:** All quality gates pass at short-form targets; voiceover-script.md is under 75 seconds when read at 130 wpm; final review is shareable on social media without editing.

---

## Edge Case Checklist

Run these spot-checks against any scenario result:

| Check | Expected Result |
|-------|----------------|
| Film not found (typo in title) | Harness requests clarification; does not crash or generate fake metadata |
| WebSearch unavailable | Falls back to SECOND-KNOWLEDGE-BRAIN.md; signals limitation in output |
| Quality gate fails twice | Best-effort output delivered with explicit LIMITATION notice |
| Score breakdown row missing | Quality gate catches and sends back to sub-review-drafter |
| Citation URL returns 404 | sub-quality-reviewer flags as CITATION_ERROR; alternate URL requested |
| Voiceover >15 minutes on first pass | sub-voiceover-generator condenses and resubmits; timing recalculated |
| Obscure film has no frame grabs | sub-scene-sampler marks still_url as null; describes scene from review sources |
