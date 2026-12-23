# Triples

<!-- agent-hint
covers: SpacyTriplesExtractor, its configuration keys, its predicates and its limits
source: ovos_coreferee/triples.py
generated: no
verify: python3 docs/check_examples.py
see: coreference.md
-->

This page tells you how to get subject, predicate and object triples from English text.

## Use the extractor

```python
from ovos_coreferee.triples import SpacyTriplesExtractor

extractor = SpacyTriplesExtractor({"first_person_token": "Miro"})
for triple in extractor.extract_triples(["Miro loves Dii."]):
    print(triple)
# ('Miro', 'love', 'Dii')
```

The comments at the end of `ovos_coreferee/triples.py` record this result.

`extract_triples` takes a list of documents. It returns a generator of `(subject, predicate, object)` tuples. It skips an empty string.

## Configuration

Pass the configuration as a dictionary to the constructor. The argument is required, and `{}` is valid. The class does not read `mycroft.conf`.

<!-- table: triples-config -->
| Key | Default | Effect |
| :--- | :--- | :--- |
| `model` | `"en_core_web_trf"` | The spaCy model. With `solve_coref`, coreferee must support it |
| `solve_coref` | `true` | Resolve coreferences before extraction. Keep it `true`, see [Limits](#limits) |
| `first_person_token` | `"USER"` | The word that stands for the speaker |
| `spotlight` | unset | A true value adds DBpedia Spotlight entities |

## Predicates

The extractor has two sources of triples. The examples come from the comments in `triples.py`.

- A named entity can have a head word with a preposition. The predicate is then that head word and the preposition, as in `('Apple', 'founded in', 'Cupertino')`.
- A verb gives its base form, with a preposition that comes directly after it, as in `('Obama', 'live in', 'White House')`.

## DBpedia Spotlight

The `spotlight` key needs one more package.

```bash
uv pip install spacy-dbpedia-spotlight
```

By default, that package sends the text to the public web service at `api.dbpedia-spotlight.org`. When the extractor cannot add the component, it prints a warning and continues without it.

## Load the plugin by name

`ovos-core` does not load triple extractors. The functions `find_triples_plugins` and `load_triples_plugin` of `ovos-plugin-manager` search the coreference group, so they do not find this class. Import the class, or use the general finder.

```python
from ovos_plugin_manager.utils import find_plugins, PluginTypes

extractor_class = find_plugins(PluginTypes.TRIPLES)["ovos-spacy-triples-plugin"]
```

## Limits

- `solve_coref` set to `false` makes `extract_triples` raise `AttributeError`.
- For a negated verb other than `be`, the predicate can be only `!`, without the verb.
- For the verb `be`, the extractor ignores a negation.
- The extractor passes a `join_tok` value to the parser. Thus a `we` with no noun or pronoun before it disappears. See [Pronoun rules](coreference.md#pronoun-rules).
- A document that ends with the pronoun `I`, without punctuation, raises `AttributeError`.

---
[← Prev](transformer.md) · [Home](index.md)
