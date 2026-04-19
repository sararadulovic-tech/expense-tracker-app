"""Hooks package."""

from hooks.event_hooks import (
    HookEvent,
    register_hook,
    trigger_hook,
    calculate_total,
    format_total,
    set_total_update_callback,
    get_total_update_callback,
    setup_default_hooks
)

__all__ = [
    "HookEvent",
    "register_hook",
    "trigger_hook",
    "calculate_total",
    "format_total",
    "set_total_update_callback",
    "get_total_update_callback",
    "setup_default_hooks"
]