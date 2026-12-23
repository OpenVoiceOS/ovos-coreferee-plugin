# Models

<!-- agent-hint
covers: the spaCy models and the coreferee model, and the error when a model is missing
source: ovos_coreferee/parser.py, ovos_coreferee/triples.py
generated: no
verify: python3 docs/check_examples.py
see: coreference.md
-->

This page tells you which models the plugin loads and how to install them.

## The three models

<!-- table: models -->
| Model | Kind | Who installs it |
| :--- | :--- | :--- |
| `en_core_web_trf` | spaCy pipeline | the plugin, when the model is missing |
| `en_core_web_lg` | spaCy pipeline, word vectors for `en_core_web_trf` | the plugin, when the model is missing |
| `coreferee_model_en` | coreferee English model | you |

The plugin calls `spacy.cli.download` for the two spaCy models. A load with a missing model thus needs a network connection.

## Install the coreferee model

The plugin does not install this model. Install it once, in the environment that runs the plugin.

```bash
uv pip install https://github.com/richardpaulhudson/coreferee/raw/master/models/coreferee_model_en.zip
```

The coreferee command `python -m coreferee install en` installs the same file. That command runs `pip`, so it needs `pip` in the environment.

## Install the spaCy models in advance

Run these commands to download the models before the first load.

```bash
python -m spacy download en_core_web_trf
python -m spacy download en_core_web_lg
```

spaCy installs a model with `pip`. spaCy 3.8.21 uses `uv` when the environment has no `pip`.

## Model versions

coreferee accepts only the spaCy model versions that its [English `config.cfg`](https://github.com/richardpaulhudson/coreferee/blob/master/coreferee/lang/en/config.cfg) lists. For another version, coreferee stops with an error.

## A missing coreferee model

Without the model, the parser does not load. coreferee raises `ModelNotSupportedError` with this message.

```text
Please load the Coreferee models for language 'en' with the command 'python -m coreferee install en'.
```

In OpenVoiceOS, the transformer then does not load. The log holds `Failed to load utterance transformer plugin: ovos-utterance-coreferee-normalizer`.

---
[← Prev](index.md) · [Home](index.md) · [Next →](coreference.md)
