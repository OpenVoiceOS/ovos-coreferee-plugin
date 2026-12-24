# Utterance transformer

<!-- agent-hint
covers: what CorefereeNormalizerPlugin adds to an utterance, its name, priority and errors
source: ovos_coreferee/opm.py, ovos_coreferee/parser.py, pyproject.toml
generated: no
verify: python3 docs/check_examples.py
see: coreference.md
-->

This page tells you what the plugin does to an utterance before intent matching. To enable it, see the [README](../README.md#configuration).

## What it adds

For each candidate utterance, the plugin keeps the original text. It then adds the resolved text after it. It removes exact duplicates and keeps the order. It returns the message context without changes.

The plugin makes the resolved text with the [parser](coreference.md). Two effects follow.

- The speaker word is `SPEAKER`. The parser writes it for `I`, `me` and `my`, unless a coreference chain gives another word.
- The parser joins tokens with spaces. A contraction or a question mark gets a space before it, so the candidate differs from the original even without a pronoun.

## Name and order

<!-- table: transformer -->
| Attribute | Value |
| :--- | :--- |
| `name` | `"ovos-coreferee-normalizer"` |
| `priority` | `1` |

The plugin does not read a priority from the configuration. The order depends on the `ovos-core` release:

- `ovos-core` 2.5.5a1 and earlier, which includes 2.1.1, runs a higher priority number first. This plugin then runs late.
- `ovos-core` 2.5.5a2 and later runs a lower number first. This plugin then runs early. An `order` list in `utterance_transformers` overrides the priorities.

The name in `mycroft.conf` is the entry point name `ovos-utterance-coreferee-normalizer`. The log messages about loading use the entry point name. The log messages about a transform use the `name` attribute. Prereleases of `ovos-plugin-manager` from 2.11.0a1 also add the `name` attribute to the `utterance_transformer_ids` list in the message context. This applies when `ovos-core` 2.5.5a2 or later runs the plugin.

## Load and errors

The plugin loads the models when OpenVoiceOS loads it. See [Models](models.md) for the error when a model is missing.

An utterance that ends with the pronoun `I`, without punctuation, raises an error in the plugin. `where am I` is an example. The plugin manager logs `ovos-coreferee-normalizer transform exception` and keeps the utterances as they were before this plugin.

---
[← Prev](coreference.md) · [Home](index.md) · [Next →](triples.md)
