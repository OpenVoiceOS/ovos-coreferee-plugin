# ovos-coreferee-plugin

<!-- agent-hint
covers: what the plugin does, how to install and enable it, and one parser example
source: ovos_coreferee/opm.py, ovos_coreferee/parser.py, ovos_coreferee/triples.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: docs/index.md
-->

This [OpenVoiceOS](https://github.com/OpenVoiceOS) plugin resolves coreferences: it replaces a pronoun with the word that the pronoun refers to. It adds the resolved text to the utterance, so that intent parsers can match it. It also extracts subject, predicate and object triples from text. It uses [spaCy](https://spacy.io) and [coreferee](https://github.com/richardpaulhudson/coreferee).

The plugin handles English only. It loads an English model, and its pronoun rules match English words.

## Install

The package is not on PyPI. Install it from a clone, in the environment that runs OpenVoiceOS. Then install the coreferee English model.

```bash
git clone https://github.com/OpenVoiceOS/ovos-coreferee-plugin
uv pip install ./ovos-coreferee-plugin
uv pip install https://github.com/richardpaulhudson/coreferee/raw/master/models/coreferee_model_en.zip
```

The plugin downloads the spaCy models `en_core_web_trf` and `en_core_web_lg` when they are missing. See [Models](docs/models.md).

## Configuration

Add the transformer to `mycroft.conf`, then restart OpenVoiceOS.

```json
{
  "utterance_transformers": {
    "ovos-utterance-coreferee-normalizer": {}
  }
}
```

The plugin reads no configuration key. The plugin manager skips the plugin when the block holds `"active": false`.

The package registers three classes.

<!-- table: entry-points -->
| Entry point group | Name | Class |
| :--- | :--- | :--- |
| `neon.plugin.text` | `ovos-utterance-coreferee-normalizer` | `ovos_coreferee.opm:CorefereeNormalizerPlugin` |
| `intentbox.coreference` | `ovos-coreferee-plugin` | `ovos_coreferee.opm:CorefereeSolver` |
| `opm.triples` | `ovos-spacy-triples-plugin` | `ovos_coreferee.triples:SpacyTriplesExtractor` |

`ovos-plugin-manager` reads the first two group names as `opm.transformer.text` and `opm.coreference`. It logs a warning for the old names.

## Example

```python
from ovos_coreferee.parser import CorefereeParser

coref = CorefereeParser(first_person_token="Miro")
print(coref.replace_corefs("My name is Miro. I like beer"))
# Miro's name is Miro. Miro likes beer
```

The comments in `ovos_coreferee/parser.py` record this result. The result depends on the models.

## Documentation

| Page | What you get there |
| :--- | :--- |
| [Models](docs/models.md) | The three models that the plugin needs, and how to get them |
| [Coreference](docs/coreference.md) | What the parser replaces, recorded results, and use from Python |
| [Utterance transformer](docs/transformer.md) | What the plugin adds to an utterance, and its limits |
| [Triples](docs/triples.md) | The triple extractor, its configuration keys, and its limits |
| [OVOS technical manual: utterance transformers](https://openvoiceos.github.io/beta-technical-manual/utterance-transformers/) | How OpenVoiceOS loads and orders utterance transformers |

## Credits

- [coreferee](https://github.com/richardpaulhudson/coreferee) finds the coreference chains.
- [spaCy](https://spacy.io) parses the text.
- [ovos-plugin-manager](https://github.com/OpenVoiceOS/ovos-plugin-manager) defines the plugin templates.

## License

Apache-2.0, as `pyproject.toml` declares.
