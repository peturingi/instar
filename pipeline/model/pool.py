"""``pool`` and ``pool.demands``."""

from dataclasses import dataclass
from typing import final

from pipeline.model.common import Node, Scalar, StringList

type Demands = Scalar | StringList
"""``pool.demands``: one demand or a list of demands (for a private pool)."""


@final
@dataclass(kw_only=True)
class Pool(Node):
    """``pool``, full syntax: demands and Microsoft-hosted pools."""

    name: Scalar | None = None
    demands: Demands | None = None
    vm_image: Scalar | None = None


type PoolRef = str | Pool
"""``pool``: a private pool by name, or the full syntax."""
