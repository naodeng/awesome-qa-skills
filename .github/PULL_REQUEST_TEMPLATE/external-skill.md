## Summary

Add `<skill-name>` to the community-recommended external Skills tables in `README.md` and `README_EN.md`.

## QA relevance

- Use case and supported checks — <describe>
- Scope and limitations — <describe>

## Upstream metadata

- Repository — <URL>
- Skill file and directory — <tag- or commit-pinned URLs>
- Plugin or package manifest — <URL or N/A>
- Version, license, and distribution channel — <values and evidence>
- Runtime, dependencies, accounts, API keys, and pricing — <details>
- Source and metadata checked on — <YYYY-MM-DD>

## Security and privacy

- Network services, telemetry, and opt-out settings — <details or none found in the checked scope>
- Scripts, hooks, permissions, and file writes — <details>
- Execution boundaries and other limitations — <details>

## Verification

- [ ] Both README entries match and use the existing tables
- [ ] Source links, version, license, and compatibility checked
- [ ] Capabilities and risks match the linked source
- [ ] Verification scope and any skipped checks are stated below

### Results

- `bash scripts/check_skills_quality.sh` — <PASS / FAIL / SKIPPED / NOT_RUN, reason>
- `SKILLS_CLI_PACKAGE="$PWD" bash scripts/check_skills_cli_compatibility.sh` — <status or N/A with reason>
- Runtime evaluation — <status, environment and sanitized evidence if run>
- CI — <status and link if available>

## Contributor disclosure

<Describe your relationship to the upstream project, or state that you are an independent contributor.>
