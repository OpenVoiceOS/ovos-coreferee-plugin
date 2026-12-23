# ovos-coreferee-plugin documentation

<!-- agent-hint
covers: the reading order of the pages and the path of an utterance through the transformer
source: ovos_coreferee/opm.py, ovos_coreferee/parser.py, ovos_coreferee/triples.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: ../README.md
-->

The plugin replaces an English pronoun with the word that it refers to, and it extracts triples from English text.

```mermaid
flowchart LR
    A[utterance] --> B[utterance transformer]
    A --> C[original text]
    B --> D[resolved text]
    C --> E[intent matching]
    D --> E
```

To install the plugin and enable it, see the [README](../README.md).

| Page | What you get there |
| :--- | :--- |
| [Models](models.md) | The three models that the plugin needs, and how to get them |
| [Coreference](coreference.md) | What the parser replaces, recorded results, and use from Python |
| [Utterance transformer](transformer.md) | What the plugin adds to an utterance in OpenVoiceOS, and its limits |
| [Triples](triples.md) | The triple extractor, its configuration keys, and its limits |
