"""Extraction missions for curated business knowledge."""

BANK_PROFILE = {
    "retain_mission": (
        "Extract business definitions, causal mechanisms, diagnostic checks, and remedies "
        "from reviewed Dataing knowledge. Preserve applicability and exceptions. Never infer "
        "a successful fix, broaden a dataset rule, or turn a hypothesis into a fact."
    ),
    "reflect_mission": (
        "Explain recurring data quality mechanisms with sources and scope. Distinguish "
        "rules from incident-specific lessons. Suggest checks to verify against live data."
    ),
    "observations_mission": (
        "Consolidate related business rules and proven diagnostic approaches within this "
        "scope. Preserve conflicting evidence, conditions, exceptions, and source facts. "
        "Never treat frequency of a past cause as evidence for a new incident."
    ),
    "enable_observations": True,
}
