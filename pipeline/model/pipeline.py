"""``pipeline`` (the document root) and ``extends``."""

from dataclasses import dataclass, field
from typing import final

from pipeline.model.common import (
    Boolean,
    Node,
    OrExpression,
    Scalar,
    StringDictionary,
    TemplateParameters,
    abstract,
)
from pipeline.model.containers import ContainerRef
from pipeline.model.jobs import Jobs, JobStrategy, Workspace
from pipeline.model.parameters import Parameters
from pipeline.model.pool import PoolRef
from pipeline.model.resources import Resources
from pipeline.model.stages import LockBehavior, Stages
from pipeline.model.steps import Steps
from pipeline.model.triggers import Pr, Schedules, Trigger
from pipeline.model.variables import Variables


@final
@dataclass(kw_only=True)
class Extends(Node):
    """``extends``: the template a pipeline extends."""

    template: Scalar | None = None
    parameters: TemplateParameters | None = None


@abstract
@dataclass(kw_only=True)
class PipelineBase(Node):
    """Root properties shared by the four pipeline forms."""

    pool: PoolRef | None = None
    name: Scalar | None = None
    append_commit_message_to_run_name: Boolean = True
    trigger: Trigger | None = None
    parameters: Parameters | None = None
    pr: Pr | None = None
    schedules: Schedules | None = None
    resources: OrExpression[Resources] | None = None
    variables: Variables | None = None
    lock_behavior: OrExpression[LockBehavior] = LockBehavior.RUN_LATEST


@final
@dataclass(kw_only=True)
class StagesPipeline(PipelineBase):
    """A pipeline with stages."""

    stages: Stages = field(kw_only=False)


@final
@dataclass(kw_only=True)
class ExtendsPipeline(PipelineBase):
    """A pipeline that extends a template."""

    extends: OrExpression[Extends] = field(kw_only=False)


@final
@dataclass(kw_only=True)
class JobsPipeline(PipelineBase):
    """A pipeline with jobs and one implicit stage."""

    jobs: Jobs = field(kw_only=False)


@final
@dataclass(kw_only=True)
class StepsPipeline(PipelineBase):
    """A pipeline with steps and one implicit job."""

    steps: Steps = field(kw_only=False)
    strategy: JobStrategy | None = None
    continue_on_error: Scalar | None = None
    container: ContainerRef | None = None
    services: StringDictionary | None = None
    workspace: OrExpression[Workspace] | None = None


type Pipeline = StagesPipeline | ExtendsPipeline | JobsPipeline | StepsPipeline
"""``pipeline``: exactly one of stages, extends, jobs or steps."""
