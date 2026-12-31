---
name: api-test-postman
description: Use this skill when you need to design Postman collections, environments, scripts, and Newman-ready API regression plans; triggers include Postman API testing, API testing, and api-test-postman.
license: PolyForm-Noncommercial-1.0.0
metadata:
  version: "1.0.6"
  compatibility: ""
  author: "Awesome QA Skills contributors"
  language: "en"
  category: "testing-types"
  source: "https://github.com/naodeng/awesome-qa-skills"
  license-url: "https://polyformproject.org/licenses/noncommercial/1.0.0"
---

# Postman API Testing (EN)

**Chinese version：** See the corresponding Chinese skill.

## When to Use

- Need outputs that should land in a Postman API testing workflow.
- The project already uses Postman or wants Postman-ready planning.

## Output Format Options

Markdown by default unless the request explicitly asks for another format.

## How to Use

1. Open `prompts/api-test-postman.md` and use it as the main prompt.
2. Add the real project context: scope, environment, constraints, risks, dependencies, and expected deliverable.
3. If the input is incomplete, return a usable first version and mark missing information and assumptions.

## Reference Files

- `prompts/api-test-postman.md`: main prompt for this skill.
- `references/framework-spec.md`: tool-specific structure and coverage notes.
- `references/setup-and-ci.md`: setup, execution, and CI notes.
- `examples/sample-context.md`: sample request context.
- `scripts/run-tests.sh`: authorized Newman execution entry point with Collection, Environment, and report verification.

## Common Pitfalls

- Do not use it with vague scope and no context.
- Do not treat every area as equally important.
- Do not skip assumptions and missing information.
- Do not treat a zero Newman exit code as proof of a successful run unless the JSON report confirms requests and assertions.

## Best Practices

- Start from the prompt file, then add only the context that matters.
- Keep the output risk-driven and executable.
- If the request is incomplete, return a usable first version and mark gaps.

## Progressive Disclosure and Host Adaptation

- Read the primary workflow [prompts/api-test-postman.md](prompts/api-test-postman.md) for each task and follow its scope and output contract.
- For tasks involving “Postman API Testing Framework Notes”, load [references/framework-spec.md](references/framework-spec.md); skip it for unrelated tasks.
- For tasks involving “Postman API Testing Setup and CI Notes”, load [references/setup-and-ci.md](references/setup-and-ci.md); skip it for unrelated tasks.
- Read `examples/sample-context.md` when checking an example format or domain scenario.
- Use packaged scripts only when execution is authorized. For Newman, provide valid Collection and Environment JSON and an exact `POSTMAN_ALLOWED_HOSTS` allowlist; the runner will not install tools and only reports success after validating JSON execution evidence. Use only reviewed inline response tests. Remove non-empty pre-request scripts and external script sources before running Newman.
- Adapt commands to the supplied host, tools, and versions. Verify availability and permissions; do not assume plugins, credentials, or a runtime are ready.
