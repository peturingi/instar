"""Building blocks shared by the whole model.

Naming: every dataclass field is the snake_case form of its YAML key
(``timeoutInMinutes`` -> ``timeout_in_minutes``). Where that conversion is not
mechanical, the exact key is kept in the field metadata under ``"yaml"``.
Defaults: where the reference states a fixed default for a key, the field
has that default (a job's ``timeout_in_minutes`` is ``60``). Every other
optional field defaults to ``None``: the key is absent, and its effective
value, if any, depends on context such as project or organization settings.
"""

from dataclasses import dataclass
from typing import Any, Self, final

type Scalar = str | int | float | bool
"""The schema's ``string``: Azure Pipelines reads any scalar as a string."""


@final
class Expression(str):
    """The schema's ``expression``: ``${{ }}``, ``$( )`` or ``$[ ]`` in a str.

    Stands in for a structured or enumerated value that is resolved later.
    """

    __slots__ = ()


@final
@dataclass
class ExpressionItem:
    """The schema's ``expressionItem``: a list item keyed by expressions.

    For example ``- ${{ if eq(parameters.sign, true) }}: [ ...steps... ]``.
    """

    entries: dict[str, Any]


def abstract[T: type](cls: T) -> T:
    """Mark a model class as abstract: only its subclasses can be created."""
    cls._abstract = True
    return cls


@abstract
@dataclass(kw_only=True)
class Node:
    """Abstract base of every mapping in the model.

    ``expression_entries`` holds the keys of the mapping that are template
    expressions (``${{ if ... }}:``, ``${{ insert }}:``) and their raw values.
    """

    expression_entries: dict[str, Any] | None = None

    def __new__(cls, *args: Any, **kwargs: Any) -> Self:
        if cls.__dict__.get("_abstract", False):
            raise TypeError(f"{cls.__name__} is abstract")
        return super().__new__(cls)


type OrExpression[T] = T | Expression
type Boolean = bool | Expression
"""The schema's ``boolean``."""
type Items[T] = list[T | ExpressionItem] | Expression
"""A YAML list whose items may be inserted by template expressions."""
type StringList = Items[Scalar]
"""The schema's ``stringList``."""
type StringDictionary = dict[str, Scalar] | Expression
"""The schema's ``stringDictionary``: name/value pairs."""
type TemplateParameters = dict[str, Any] | Expression
"""The schema's ``templateParameters``: values passed to a template."""
type TemplateContext = dict[str, Any] | Expression
"""The schema's ``templateContext``."""
