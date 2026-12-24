# Coreference

<!-- agent-hint
covers: CorefereeParser rules, recorded results and the CorefereeSolver class
source: ovos_coreferee/parser.py, ovos_coreferee/opm.py
generated: no
verify: python3 docs/check_examples.py
see: transformer.md
-->

This page tells you what the parser replaces and how to call it from Python.

## Use the parser

```python
from ovos_coreferee.parser import CorefereeParser

coref = CorefereeParser(first_person_token="Miro")
print(coref.replace_corefs("My name is Miro. I like beer"))
# Miro's name is Miro. Miro likes beer
```

`CorefereeParser` takes two arguments.

<!-- table: parser-args -->
| Argument | Default | Effect |
| :--- | :--- | :--- |
| `model` | `"en_core_web_trf"` | The spaCy model to load |
| `first_person_token` | `"SPEAKER"` | The word that stands for the speaker |

`replace_corefs(text, join_tok=None)` returns a string. The parser does not use the content of `join_tok`. A value other than `None` changes the rule for `we`, as the next section tells.

## Pronoun rules

The parser first applies fixed rules to the words that spaCy tags as pronouns. The match ignores case.

<!-- table: rules -->
| Word | Replacement |
| :--- | :--- |
| `me` | the speaker word |
| `i` | the speaker word. A next word `have` becomes `has`, and a next verb that ends in `e` gets an `s` |
| `my`, `mine` | the speaker word with `'s` |
| `who` | the last proper noun before it, when there is one |
| `we` | all nouns, proper nouns and pronouns from the start of the text up to it, when there are two or more |

With a `join_tok` value, the rule for `we` applies to any number of words before it. With one word, `we` becomes that word. With none, the parser removes `we`.

## Coreference chains

The parser then reads the chains that coreferee finds. A chain holds the mentions of one referent. A group mention names more than one thing.

- For a chain without a group mention, the parser picks the longest proper noun. Without a proper noun, it picks the longest noun. That word replaces each other mention.
- A chain without a noun stays as it is.
- For a chain with a group mention, the parser joins the words of the largest mention with `and`. That text replaces each one-word mention.

A chain result overrides a pronoun rule for the same word.

## Output form

The result joins the spaCy tokens with one space. The parser then removes the space before a comma and before a full stop. Other punctuation keeps the space.

## Recorded results

The comments at the end of `ovos_coreferee/parser.py` record these results with the speaker word `Miro`. The results depend on the models, and some are not good English.

<!-- table: examples -->
| Input | Result |
| :--- | :--- |
| I love my baby | Miro loves Miro's baby |
| The ring belongs to me! | The ring belongs to Miro ! |
| The ring is mine! My birthday gift, my precious | The ring is Miro's ! Miro's birthday gift, Miro's precious |
| I have a dog, a cat and a bird. we are a happy family | Miro has a dog, a cat and a bird. Miro, dog, cat and bird are a happy family |
| Barrack Obama was born in Hawaii. He was president of the United States and lived in the White House. | Barrack Obama was born in Hawaii. Obama was president of the United States and lived in the White House. |
| London has been a major settlement for two millennia. It was founded by the Romans, who named it Londinium. | London has been a major settlement for two millennia. settlement was founded by the Romans, Romans named settlement Londinium. |

## A text that ends with "I"

A text that ends with the pronoun `I`, without punctuation, raises `AttributeError`. An example is `where am I`.

## Use the solver class

`CorefereeSolver` is a coreference solver for `ovos-plugin-manager`.

```python
from ovos_coreferee.opm import CorefereeSolver

solver = CorefereeSolver()
print(solver.replace_coreferences("My name is Miro. I like beer"))
```

- The solver uses the speaker word `SPEAKER` and the model `en_core_web_trf`. No configuration key changes them.
- It ignores the `lang` argument.
- All instances share one parser. The first call loads it.
- It does not implement `contains_corefs`, so a call to that method raises `NotImplementedError`.

Prereleases of `ovos-plugin-manager` mark the base class `CoreferenceSolverEngine` as deprecated.

`ovos-core` does not load coreference solvers. Code that uses `OVOSCoreferenceSolverFactory` reads the solver name from the `coref` section.

```json
{
  "coref": {
    "module": "ovos-coreferee-plugin"
  }
}
```

---
[← Prev](models.md) · [Home](index.md) · [Next →](transformer.md)
