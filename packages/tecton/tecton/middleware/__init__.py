"""Tecton middleware - custom AgentMiddleware implementations."""

from tecton.middleware.budget import BudgetEnforcementMiddleware
from tecton.middleware.budget_pause import BudgetPauseManager, BudgetPolicy
from tecton.middleware.context_engineering import (
    ModelCapabilities,
    build_cache_optimized_prompt,
    coerce_json_string,
    coerce_nullish,
    handle_hallucinated_tool,
)
from tecton.middleware.engagement import EngagementContextMiddleware
from tecton.middleware.event_logging import EventLogMiddleware
from tecton.middleware.filesystem import FilesystemMiddleware
from tecton.middleware.hitl import (
    DEFAULT_HIGH_IMPACT_POLICY,
    ApprovalDecision,
    ApprovalPolicyRule,
    ApprovalRequest,
    ApprovalTransport,
    FileBackedApprovalTransport,
    HITLApprovalMiddleware,
    InProcessApprovalTransport,
)
from tecton.middleware.kg import KGMiddleware
from tecton.middleware.notifications import (
    SandboxNotificationMiddleware,
)
from tecton.middleware.operator_steering import OperatorSteeringMiddleware
from tecton.middleware.opplan import OPPLANMiddleware
from tecton.middleware.output_bounds import BoundedOutputMiddleware
from tecton.middleware.parallel_dispatch import ParallelDispatchMiddleware
from tecton.middleware.prompt_injection_shield import (
    PromptInjectionShieldMiddleware,
)
from tecton.middleware.scan_resume import ScanResumeManager
from tecton.middleware.skillogy import SkillogyMiddleware, maybe_install_skillogy
from tecton.middleware.skills import SkillsMiddleware
from tecton.middleware.time_window import TimeWindowMiddleware
from tecton.middleware.tool_call_ids import ToolCallIdSanitizingMiddleware
from tecton.middleware.untrusted_output import UntrustedOutputMiddleware

__all__ = [
    "ApprovalDecision",
    "ApprovalPolicyRule",
    "ApprovalRequest",
    "ApprovalTransport",
    "BudgetEnforcementMiddleware",
    "DEFAULT_HIGH_IMPACT_POLICY",
    "EngagementContextMiddleware",
    "EventLogMiddleware",
    "FileBackedApprovalTransport",
    "FilesystemMiddleware",
    "HITLApprovalMiddleware",
    "InProcessApprovalTransport",
    "KGMiddleware",
    "OPPLANMiddleware",
    "PromptInjectionShieldMiddleware",
    "OperatorSteeringMiddleware",
    "ParallelDispatchMiddleware",
    "SandboxNotificationMiddleware",
    "SkillogyMiddleware",
    "SkillsMiddleware",
    "TimeWindowMiddleware",
    "ToolCallIdSanitizingMiddleware",
    "UntrustedOutputMiddleware",
    "maybe_install_skillogy",
    "BoundedOutputMiddleware",
    "ScanResumeManager",
    "BudgetPauseManager",
    "BudgetPolicy",
    "ModelCapabilities",
    "coerce_nullish",
    "coerce_json_string",
    "handle_hallucinated_tool",
    "build_cache_optimized_prompt",
]
