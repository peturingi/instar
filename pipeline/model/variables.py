"""``variables`` and the three kinds of variable list item."""

from dataclasses import dataclass, field
from typing import final

from pipeline.model.common import (
    Boolean,
    Items,
    Node,
    Scalar,
    TemplateParameters,
)


@final
@dataclass(kw_only=True)
class Variable(Node):
    """``variables.name``: a variable in the full syntax."""

    name: Scalar = field(kw_only=False)
    value: Scalar | None = None
    readonly: Boolean = False


@final
@dataclass(kw_only=True)
class VariableGroup(Node):
    """``variables.group``: a reference to a variable group."""

    group: Scalar = field(kw_only=False)


@final
@dataclass(kw_only=True)
class VariableTemplate(Node):
    """``variables.template``: variables defined in a template."""

    template: Scalar = field(kw_only=False)
    parameters: TemplateParameters | None = None


type Variables = (
    dict[str, Scalar] | Items[Variable | VariableGroup | VariableTemplate]
)
"""``variables``: name/value pairs, or a list of variable items."""
