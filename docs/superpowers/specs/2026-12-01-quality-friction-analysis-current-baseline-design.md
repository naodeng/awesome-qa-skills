# Quality Friction Analysis Skill Design

## Intent

Add an independently installable Chinese and English Skill for QA and engineering teams that need evidence-bounded analysis of delivery friction, quality-control value, AI verification overhead, and improvement results.

## Goals

- Preserve the supplied eight-dimension analysis, friction classifications, evidence rules, control safeguards, comparable metrics, and validation loop.
- Add matching `quality-friction-analysis` leaf packages under `skills/{zh,en}/testing-types/`.
- Make both packages discoverable through the repository catalog and README surfaces and record version `1.0.0`.

## Non-goals

- Import the accompanying blog, toolkit, images, or ZIP packages.
- Create a new capability registry, host adapter, orchestration agent, or runtime.
- Change project controls, run production actions, or approve releases.

## Approach

Adapt the supplied bilingual packages to current repository metadata and structure. Keep the capability distinct from `testing-bottleneck-analysis`: it scans delivery-wide friction, control effectiveness, and AI cost; it does not replace queue/capacity analysis or make release decisions.

## Constraints

- Set both new packages to version `1.0.0`, with one canonical ID across directory, frontmatter, and OpenAI metadata.
- Keep each leaf package self-contained and default to read-only analysis.
- Do not invent data, causes, execution results, or quality gains. Preserve necessary controls unless an equivalent is validated and authorized.
- The current repository baseline has 290 Skills per language; adding one testing type makes 291 per language, 270 testing types, and 582 physical directories.

## Deliverables and validation

Add both packages, update bilingual catalog and README surfaces plus the version histories and current-count documents, and regenerate the physical and governance inventories. Run repository quality and CLI compatibility gates and both Skill Evals when their runner and engine are available. Report structural checks separately from model behavior evidence.
