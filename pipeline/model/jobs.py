"""``jobs``: jobs, deployment jobs, job templates and their parts."""

from dataclasses import dataclass, field
from enum import StrEnum
from typing import final

from pipeline.model.common import (
    Expression,
    Items,
    Node,
    OrExpression,
    Scalar,
    StringDictionary,
    StringList,
    TemplateContext,
    TemplateParameters,
    abstract,
)
from pipeline.model.containers import ContainerRef
from pipeline.model.pool import PoolRef
from pipeline.model.steps import Steps
from pipeline.model.variables import Variables


@final
class WorkspaceClean(StrEnum):
    OUTPUTS = "outputs"
    RESOURCES = "resources"
    ALL = "all"


@final
@dataclass(kw_only=True)
class Workspace(Node):
    """``workspace``: workspace options on the agent."""

    clean: OrExpression[WorkspaceClean] | None = None


@final
@dataclass(kw_only=True)
class JobUses(Node):
    """``jobs.job.uses``: resources the job needs, not referenced elsewhere."""

    repositories: StringList | None = None
    pools: StringList | None = None


# --- jobs.job.strategy -------------------------------------------------------

type Matrix = dict[str, dict[str, Scalar | None] | Expression] | Expression
"""``{ job name: { variable: value } }``."""


@final
@dataclass(kw_only=True)
class MatrixStrategy(Node):
    """``jobs.job.strategy``: one copy of the job per matrix entry."""

    matrix: Matrix | None = None
    max_parallel: Scalar | None = None


@final
@dataclass(kw_only=True)
class ParallelStrategy(Node):
    """``jobs.job.strategy``: run the job this many times."""

    parallel: Scalar = field(kw_only=False)


type JobStrategy = MatrixStrategy | ParallelStrategy | Expression

# --- jobs.deployment.strategy ------------------------------------------------


@abstract
@dataclass(kw_only=True)
class LifecycleHook(Node):
    """Steps of one deployment lifecycle hook, and the pool they run in."""

    steps: Steps | None = None
    pool: PoolRef | None = None


@final
class PreDeployHook(LifecycleHook):
    """``preDeployHook``: initializes resources before deployment starts."""


@final
class DeployHook(LifecycleHook):
    """``deployHook``: deploys the application."""


@final
class RouteTrafficHook(LifecycleHook):
    """``routeTrafficHook``: serves traffic to the updated version."""


@final
class PostRouteTrafficHook(LifecycleHook):
    """``postRouteTrafficHook``: runs after traffic is routed."""


@final
class OnFailureHook(LifecycleHook):
    """``onFailureHook``: rollback or clean-up when a step fails."""


@final
class OnSuccessHook(LifecycleHook):
    """``onSuccessHook``: clean-up when all steps succeed."""


@final
@dataclass(kw_only=True)
class OnSuccessOrFailureHook(Node):
    """``onSuccessOrFailureHook``."""

    failure: OrExpression[OnFailureHook] | None = None
    success: OrExpression[OnSuccessHook] | None = None


@abstract
@dataclass(kw_only=True)
class LifecycleStrategy(Node):
    """The lifecycle hooks shared by the three deployment strategies."""

    pre_deploy: OrExpression[PreDeployHook] | None = None
    deploy: OrExpression[DeployHook] | None = None
    route_traffic: OrExpression[RouteTrafficHook] | None = None
    post_route_traffic: OrExpression[PostRouteTrafficHook] | None = None
    on: OrExpression[OnSuccessOrFailureHook] | None = None


@final
@dataclass(kw_only=True)
class RunOnceStrategy(LifecycleStrategy):
    """``jobs.deployment.strategy.runOnce``: runs each hook one time."""


@final
@dataclass(kw_only=True)
class RollingStrategy(LifecycleStrategy):
    """``jobs.deployment.strategy.rolling``: replaces a fixed set at a time."""

    max_parallel: Scalar | None = None


@final
@dataclass(kw_only=True)
class CanaryStrategy(LifecycleStrategy):
    """``jobs.deployment.strategy.canary``: rolls out to a subset first."""

    increments: StringList | None = None


@final
@dataclass(kw_only=True)
class DeploymentStrategy(Node):
    """``jobs.deployment.strategy``: exactly one of the three strategies."""

    run_once: OrExpression[RunOnceStrategy] | None = None
    rolling: OrExpression[RollingStrategy] | None = None
    canary: OrExpression[CanaryStrategy] | None = None

    def __post_init__(self) -> None:
        chosen = sum(
            s is not None for s in (self.run_once, self.rolling, self.canary)
        )
        if chosen + len(self.expression_entries or {}) != 1:
            raise ValueError(
                "a deployment strategy is exactly one of "
                "runOnce, rolling or canary"
            )


@final
@dataclass(kw_only=True)
class Environment(Node):
    """``jobs.deployment.environment``, full syntax."""

    name: Scalar | None = None
    resource_name: Scalar | None = None
    resource_id: Scalar | None = None
    resource_type: Scalar | None = None
    tags: Scalar | None = None


type EnvironmentRef = str | Environment
"""``jobs.deployment.environment``: a name, or the full syntax."""

# --- jobs ---------------------------------------------------------------------


@abstract
@dataclass(kw_only=True)
class JobBase(Node):
    """Properties common to ``jobs.job`` and ``jobs.deployment``."""

    display_name: Scalar | None = None
    depends_on: Scalar | StringList | None = None
    condition: Scalar | None = None
    continue_on_error: Scalar | None = None
    timeout_in_minutes: Scalar | None = None
    cancel_timeout_in_minutes: Scalar | None = None
    variables: Variables | None = None
    pool: PoolRef | None = None
    container: ContainerRef | None = None
    services: StringDictionary | None = None
    workspace: OrExpression[Workspace] | None = None
    uses: OrExpression[JobUses] | None = None
    template_context: TemplateContext | None = None


@final
@dataclass(kw_only=True)
class Job(JobBase):
    """``jobs.job``: a collection of steps run by an agent or on a server."""

    job: str = field(kw_only=False)
    timeout_in_minutes: Scalar = 60
    strategy: JobStrategy | None = None
    steps: Steps | None = None


@final
@dataclass(kw_only=True)
class DeploymentJob(JobBase):
    """``jobs.deployment``: steps run sequentially against an environment."""

    deployment: str = field(kw_only=False)
    environment: EnvironmentRef | None = None
    strategy: OrExpression[DeploymentStrategy] | None = None


@final
@dataclass(kw_only=True)
class JobTemplate(Node):
    """``jobs.template``: jobs defined in another file."""

    template: Scalar = field(kw_only=False)
    parameters: TemplateParameters | None = None


type Jobs = Items[Job | DeploymentJob | JobTemplate]
"""``jobs``: the jobs that make up the work of a stage."""
