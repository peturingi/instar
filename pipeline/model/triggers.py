"""``trigger``, ``pr``, ``schedules`` and the include/exclude filters."""

from dataclasses import dataclass, field
from typing import Literal

from pipeline.model.common import (
    Boolean,
    Items,
    Node,
    OrExpression,
    Scalar,
    StringList,
)


@dataclass(kw_only=True)
class IncludeExcludeFilters(Node):
    """``includeExcludeFilters``: lists of items to include or exclude."""

    include: StringList | None = None
    exclude: StringList | None = None


type IncludeExcludeStringFilters = StringList | IncludeExcludeFilters
"""``includeExcludeStringFilters``: a list to include, or both lists."""


@dataclass(kw_only=True)
class CiTrigger(Node):
    """``trigger``, full syntax: continuous integration (push) trigger."""

    batch: Boolean | None = None
    branches: OrExpression[IncludeExcludeFilters] | None = None
    paths: OrExpression[IncludeExcludeFilters] | None = None
    tags: OrExpression[IncludeExcludeFilters] | None = None


type Trigger = Literal["none"] | StringList | CiTrigger
"""``trigger``: ``none`` to disable, a list of branches, or the full syntax."""


@dataclass(kw_only=True)
class PrTrigger(Node):
    """``pr``, full syntax: pull request trigger."""

    auto_cancel: Boolean | None = None
    branches: OrExpression[IncludeExcludeFilters] | None = None
    paths: OrExpression[IncludeExcludeFilters] | None = None
    drafts: Boolean | None = None


type Pr = Literal["none"] | StringList | PrTrigger
"""``pr``: ``none`` to disable, a list of branches, or the full syntax."""


@dataclass(kw_only=True)
class CronSchedule(Node):
    """``schedules.cron``: a schedule on which branches are built."""

    cron: Scalar = field(kw_only=False)
    display_name: Scalar | None = None
    branches: OrExpression[IncludeExcludeFilters] | None = None
    batch: Boolean | None = None
    always: Boolean | None = None


type Schedules = Items[CronSchedule]
"""``schedules``: the scheduled triggers of the pipeline."""
