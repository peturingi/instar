"""``jobs.job.container`` and ``mountReadOnly``."""

from dataclasses import dataclass, field
from typing import final

from pipeline.model.common import (
    Boolean,
    Node,
    OrExpression,
    Scalar,
    StringDictionary,
    StringList,
    abstract,
)


@final
@dataclass(kw_only=True)
class MountReadOnly(Node):
    """``mountReadOnly``: volumes to mount read-only."""

    work: Boolean = False
    externals: Boolean = False
    tools: Boolean = False
    tasks: Boolean = False


@abstract
@dataclass(kw_only=True)
class ContainerOptions(Node):
    """Options common to a job container and a container resource."""

    endpoint: Scalar | None = None
    env: StringDictionary | None = None
    map_docker_socket: Boolean = False
    options: Scalar | None = None
    ports: StringList | None = None
    volumes: StringList | None = None
    mount_read_only: OrExpression[MountReadOnly] | None = None


@final
@dataclass(kw_only=True)
class JobContainer(ContainerOptions):
    """``jobs.job.container``, full syntax: an image tag with options."""

    image: Scalar = field(kw_only=False)


type ContainerRef = str | JobContainer
"""``jobs.job.container``: an alias or image name, or the full syntax."""
