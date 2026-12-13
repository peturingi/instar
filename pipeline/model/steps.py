"""``steps``, every step type, and ``target``."""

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
    StringDictionary,
    StringList,
    TemplateParameters,
    abstract,
)


@final
class LoggingCommands(StrEnum):
    ANY = "any"
    RESTRICTED = "restricted"


type SettableVariables = Literal["none"] | StringList
"""``target.settableVariables``: ``none``, or the variables a step may set."""


@final
@dataclass(kw_only=True)
class StepTarget(Node):
    """``target``, full syntax: where a step runs and what it may do."""

    container: Scalar = "host"
    commands: OrExpression[LoggingCommands] = LoggingCommands.ANY
    settable_variables: SettableVariables | None = None


type Target = str | StepTarget
"""``target``: ``host``, a container name, or the full syntax."""


@abstract
@dataclass(kw_only=True)
class Step(Node):
    """Properties common to every step except a template reference."""

    condition: Scalar | None = None
    continue_on_error: Boolean | None = None
    display_name: Scalar | None = None
    target: Target | None = None
    enabled: Boolean | None = None
    env: StringDictionary | None = None
    name: str | None = None
    timeout_in_minutes: Scalar | None = None
    retry_count_on_task_failure: Scalar | None = None


@final
@dataclass(kw_only=True)
class TaskStep(Step):
    """``steps.task``: runs a task."""

    task: str = field(kw_only=False)
    inputs: StringDictionary | None = None
    timeout_in_minutes: int | Expression | None = None
    retry_count_on_task_failure: int | Expression | None = None


@final
@dataclass(kw_only=True)
class ScriptStep(Step):
    """``steps.script``: cmd.exe on Windows, Bash elsewhere."""

    script: str = field(kw_only=False)
    fail_on_stderr: Scalar | None = None
    working_directory: Scalar | None = None


@final
@dataclass(kw_only=True)
class BashStep(Step):
    """``steps.bash``: Bash on Windows, macOS and Linux."""

    bash: str = field(kw_only=False)
    fail_on_stderr: Scalar | None = None
    working_directory: Scalar | None = None


@final
@dataclass(kw_only=True)
class PowerShellStep(Step):
    """``steps.powershell``: Windows PowerShell on Windows, pwsh elsewhere."""

    powershell: str = field(kw_only=False)
    error_action_preference: Scalar = "stop"
    fail_on_stderr: Scalar | None = None
    ignore_last_exit_code: Scalar = field(
        default=False, metadata={"yaml": "ignoreLASTEXITCODE"}
    )
    working_directory: Scalar | None = None


@final
@dataclass(kw_only=True)
class PwshStep(Step):
    """``steps.pwsh``: PowerShell Core on Windows, macOS and Linux."""

    pwsh: str = field(kw_only=False)
    error_action_preference: Scalar = "stop"
    fail_on_stderr: Scalar | None = None
    ignore_last_exit_code: Scalar | None = field(
        default=None, metadata={"yaml": "ignoreLASTEXITCODE"}
    )
    working_directory: Scalar | None = None


@final
@dataclass(kw_only=True)
class CheckoutStep(Step):
    """``steps.checkout``: ``self``, ``none``, or a repository."""

    checkout: str = field(kw_only=False)
    clean: Boolean | None = None
    fetch_depth: Scalar | None = None
    fetch_filter: Scalar | None = None
    fetch_tags: Scalar | None = None
    lfs: Scalar = False
    persist_credentials: Scalar = False
    submodules: Scalar = False
    path: Scalar | None = None
    sparse_checkout_directories: Scalar | None = None
    sparse_checkout_patterns: Scalar | None = None
    workspace_repo: Boolean = False


@final
@dataclass(kw_only=True)
class DownloadStep(Step):
    """``steps.download``: ``current``, a pipeline resource, or ``none``."""

    download: str = field(kw_only=False)
    artifact: Scalar | None = None
    patterns: Scalar | None = None


@final
@dataclass(kw_only=True)
class DownloadBuildStep(Step):
    """``steps.downloadBuild``: downloads build artifacts."""

    download_build: str = field(kw_only=False)
    artifact: Scalar | None = None
    path: Scalar | None = None
    patterns: Scalar | None = None


@final
@dataclass(kw_only=True)
class GetPackageStep(Step):
    """``steps.getPackage``: downloads a package from a feed."""

    get_package: str = field(kw_only=False)
    path: Scalar | None = None


@final
@dataclass(kw_only=True)
class PublishStep(Step):
    """``steps.publish``: publishes a file or folder as a pipeline artifact."""

    publish: str = field(kw_only=False)
    artifact: Scalar | None = None


@final
@dataclass(kw_only=True)
class ReviewAppStep(Step):
    """``steps.reviewApp``: creates an environment resource dynamically."""

    review_app: str = field(kw_only=False)


@final
@dataclass(kw_only=True)
class StepTemplate(Node):
    """``steps.template``: steps defined in another file."""

    template: Scalar = field(kw_only=False)
    parameters: TemplateParameters | None = None


type AnyStep = (
    TaskStep
    | ScriptStep
    | PowerShellStep
    | PwshStep
    | BashStep
    | CheckoutStep
    | DownloadStep
    | DownloadBuildStep
    | GetPackageStep
    | PublishStep
    | StepTemplate
    | ReviewAppStep
)
type Steps = Items[AnyStep]
"""``steps``: the linear sequence of operations that make up a job."""
