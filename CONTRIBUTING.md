# Contributing to Awesome Pion

Contributions are welcome! Please read these guidelines before opening a pull request.

## Guidelines

1. **Public and accessible only**: Every linked repository, documentation page, or application must be publicly accessible (no private repositories, broken links, or internal-only URLs).
2. **Real Pion content**: Projects should be written in [Pion](https://github.com/AFK-surf/pion), target the Pion ecosystem (tooling, bindings, editors, formal verification, packages), or ship substantial production components in Pion.
3. **Format**:
   - Use `- [Name](https://url) - Concise description ending with a period.`
   - Keep descriptions factual, neutral, and under one sentence (no marketing hype).
   - Keep entries sorted alphabetically within each section (except where an explicit ordering like progression or core-first makes more sense).
   - Do not edit the auto-generated `Official Package Ecosystem` block by hand; run `python3 scripts/sync_packages.py --fetch` instead.
4. **One addition per PR**: Prefer focused pull requests so each entry can be verified quickly.

## Validation

Run the local checks before submitting a PR:

```sh
python3 scripts/check.py
python3 scripts/sync_packages.py --fetch --check
# Optional live link check:
python3 scripts/check.py --check-links
```
