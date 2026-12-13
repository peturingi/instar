"""``parameters`` and ``parameters.parameter``."""

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any, final

from pipeline.model.common import (
    Expression,
    ExpressionItem,
    Node,
    OrExpression,
    Scalar,
    StringList,
)


@final
class ParameterType(StrEnum):
    STRING = "string"
    NUMBER = "number"
    BOOLEAN = "boolean"
    OBJECT = "object"
    STEP = "step"
    STEP_LIST = "stepList"
    JOB = "job"
    JOB_LIST = "jobList"
    DEPLOYMENT = "deployment"
    DEPLOYMENT_LIST = "deploymentList"
    STAGE = "stage"
    STAGE_LIST = "stageList"


@final
@dataclass(kw_only=True)
class Parameter(Node):
    """``parameters.parameter``: a value passed to a pipeline or template."""

    name: Scalar = field(kw_only=False)
    display_name: Scalar | None = None
    type: OrExpression[ParameterType] | None = None
    default: Any = None
    values: StringList | None = None


type Parameters = list[Parameter | ExpressionItem] | dict[str, Any] | Expression
"""``parameters``: a parameter list, or a template's name/default mapping."""
