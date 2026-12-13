"""``stages``, ``stages.stage`` and ``stages.template``."""

from dataclasses import dataclass, field
from enum import StrEnum

from pipeline.model.common import (
    Boolean,
    Items,
    Node,
    OrExpression,
    Scalar,
    StringList,
    TemplateContext,
    TemplateParameters,
)
from pipeline.model.jobs import Jobs
from pipeline.model.pool import PoolRef
from pipeline.model.variables import Variables


class LockBehavior(StrEnum):
    SEQUENTIAL = "sequential"
    RUN_LATEST = "runLatest"


class StageTrigger(StrEnum):
    MANUAL = "manual"
    AUTOMATIC = "automatic"


@dataclass(kw_only=True)
class Stage(Node):
    """``stages.stage``: a collection of related jobs."""

    stage: str = field(kw_only=False)
    group: Scalar | None = None
    display_name: Scalar | None = None
    pool: PoolRef | None = None
    depends_on: Scalar | StringList | None = None
    condition: Scalar | None = None
    variables: Variables | None = None
    jobs: Jobs | None = None
    lock_behavior: OrExpression[LockBehavior] | None = None
    trigger: OrExpression[StageTrigger] = StageTrigger.AUTOMATIC
    is_skippable: Boolean = True
    template_context: TemplateContext | None = None


@dataclass(kw_only=True)
class StageTemplate(Node):
    """``stages.template``: stages defined in another file."""

    template: Scalar = field(kw_only=False)
    parameters: TemplateParameters | None = None


type Stages = Items[Stage | StageTemplate]
"""``stages``: the stages of a pipeline."""
