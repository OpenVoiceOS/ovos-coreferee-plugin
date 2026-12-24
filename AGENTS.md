# Agent notes: ovos-coreferee-plugin

An OpenVoiceOS plugin that resolves English coreferences and extracts triples with spaCy and coreferee.

## Map

| Path | Holds |
| :--- | :--- |
| `ovos_coreferee/parser.py` | `CorefereeParser`: model load, pronoun rules, coreference chains |
| `ovos_coreferee/opm.py` | `CorefereeSolver` and the utterance transformer `CorefereeNormalizerPlugin` |
| `ovos_coreferee/triples.py` | `DependencyParser` and `SpacyTriplesExtractor` |
| `ovos_coreferee/version.py` | Version block that the release automation edits |
| `pyproject.toml` | Metadata, dependencies and the three entry points |
| `docs/` | User pages, and `check_examples.py`, which compares their tables with the source |
| `.github/workflows/` | Build, label, alpha release and stable release |

## Commands

The `build-tests.yml` workflow builds the package and installs the wheel. It sets no test path, and the repository has no tests. No workflow runs a lint.

```bash
uv build
uv venv
uv pip install --python .venv/bin/python dist/*.whl
python3 docs/check_examples.py
```

`docs/check_examples.py` needs only the standard library. No workflow runs it.

To load a parser, you also need the coreferee English model. See `docs/models.md`.

## Rules

- Open pull requests against `dev`. A merge to `dev` runs `release_workflow.yml`, the alpha release.
- A push to `master` or `main` runs `publish_stable.yml`.
- Do not edit `version.py` by hand.
- `build-tests.yml` lists the Python versions that a pull request builds on.
- When you change an entry point, a default, a pronoun rule or a recorded result, run `docs/check_examples.py`.
