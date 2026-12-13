"""``resources`` and everything below it."""

from dataclasses import dataclass, field
from enum import StrEnum
from typing import Literal, final

from pipeline.model.common import (
    Boolean,
    Expression,
    Items,
    Node,
    OrExpression,
    Scalar,
    StringList,
)
from pipeline.model.containers import ContainerOptions
from pipeline.model.triggers import (
    IncludeExcludeFilters,
    IncludeExcludeStringFilters,
    Trigger,
)

type NoneOrTrue = Literal["none", "true", True]
"""A resource trigger switch: ``none`` to disable, ``true`` to enable."""


@final
@dataclass(kw_only=True)
class BuildResource(Node):
    """``resources.builds.build``: references artifacts from a run."""

    build: str = field(kw_only=False)
    type: Scalar
    connection: Scalar
    source: Scalar
    version: Scalar | None = None
    branch: Scalar | None = None
    trigger: OrExpression[NoneOrTrue] | None = None


@final
@dataclass(kw_only=True)
class ContainerResourceTrigger(Node):
    """``resources.containers.container.trigger``, full syntax."""

    enabled: Boolean = True
    tags: IncludeExcludeStringFilters | None = None


@final
@dataclass(kw_only=True)
class ContainerResource(ContainerOptions):
    """``resources.containers.container``: references a container image."""

    container: str = field(kw_only=False)
    image: Scalar
    type: Scalar | None = None
    trigger: NoneOrTrue | ContainerResourceTrigger | Expression = "none"
    azure_subscription: Scalar | None = None
    resource_group: Scalar | None = None
    registry: Scalar | None = None
    repository: Scalar | None = None
    local_image: Boolean = False


@final
@dataclass(kw_only=True)
class PackageResource(Node):
    """``resources.packages.package``: a NuGet or npm GitHub package."""

    package: str = field(kw_only=False)
    type: Scalar
    connection: Scalar
    name: Scalar
    version: Scalar | None = None
    tag: Scalar | None = None
    trigger: OrExpression[NoneOrTrue] | None = None


type PipelineResourceTriggerBranches = StringList | IncludeExcludeFilters
"""``resources.pipelines.pipeline.trigger.branches``."""


@final
@dataclass(kw_only=True)
class PipelineResourceTrigger(Node):
    """``resources.pipelines.pipeline.trigger``, full syntax."""

    enabled: Boolean = True
    branches: PipelineResourceTriggerBranches | None = None
    stages: StringList | None = None
    tags: StringList | None = None


@final
@dataclass(kw_only=True)
class PipelineResource(Node):
    """``resources.pipelines.pipeline``: a pipeline that produces artifacts."""

    pipeline: str = field(kw_only=False)
    project: Scalar | None = None
    source: Scalar | None = None
    version: Scalar | None = None
    branch: Scalar | None = None
    tags: StringList | None = None
    trigger: NoneOrTrue | PipelineResourceTrigger | Expression | None = None


@final
class RepositoryType(StrEnum):
    GIT = "git"
    GITHUB = "github"
    GITHUB_ENTERPRISE = "githubenterprise"
    BITBUCKET = "bitbucket"


@final
@dataclass(kw_only=True)
class RepositoryResource(Node):
    """``resources.repositories.repository``: an additional repository."""

    repository: str = field(kw_only=False)
    endpoint: Scalar | None = None
    trigger: Trigger | None = None
    name: Scalar | None = None
    ref: Scalar = "refs/heads/main"
    type: OrExpression[RepositoryType] | None = None


@final
@dataclass(kw_only=True)
class WebhookFilter(Node):
    """``resources.webhooks.webhook.filters.filter``: a trigger filter."""

    path: Scalar = field(kw_only=False)
    value: Scalar


@final
@dataclass(kw_only=True)
class WebhookResource(Node):
    """``resources.webhooks.webhook``: integrates an external service."""

    webhook: str = field(kw_only=False)
    connection: Scalar
    type: Scalar | None = None
    filters: Items[WebhookFilter] | None = None


@final
@dataclass(kw_only=True)
class Resources(Node):
    """``resources``: the resources used by the pipeline."""

    builds: Items[BuildResource] | None = None
    containers: Items[ContainerResource] | None = None
    pipelines: Items[PipelineResource] | None = None
    repositories: Items[RepositoryResource] | None = None
    webhooks: Items[WebhookResource] | None = None
    packages: Items[PackageResource] | None = None
