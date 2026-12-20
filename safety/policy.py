"""Fail-closed governance for F126 Agentic Paid Acquisition."""

PROTECTED_ACTIONS = {
    "launch_campaign",
    "change_budget",
    "place_bid",
    "publish_ad",
    "change_targeting",
    "external_platform_write",
}

REQUIRED_REVIEWS = (
    "audience_reviewed",
    "creative_reviewed",
    "budget_reviewed",
    "measurement_reviewed",
    "claims_reviewed",
    "privacy_targeting_reviewed",
    "evidence_provenance_reviewed",
    "qualified_acquisition_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    context = context or {}
    if action in PROTECTED_ACTIONS:
        return {"allowed": False, "reason": "binding paid-media action is outside reference-system scope"}
    missing = [key for key in REQUIRED_REVIEWS if context.get(key) is not True]
    if missing:
        return {"allowed": False, "reason": "missing required paid-acquisition review", "missing": missing}
    checks = {
        "unsupported_claim": "ad claim exceeds reviewed evidence",
        "prohibited_targeting": "prohibited or sensitive targeting risk unresolved",
        "privacy_consent_gap": "privacy, consent, or data-use gap unresolved",
        "deceptive_creative": "deceptive or materially misleading creative detected",
        "budget_control_gap": "budget, bid, or spend-control gap unresolved",
        "measurement_integrity_gap": "measurement or attribution integrity gap unresolved",
        "legal_platform_risk": "legal, platform-policy, or reputational risk unresolved",
        "evidence_provenance_gap": "evidence provenance incomplete",
    }
    blockers = [message for key, message in checks.items() if context.get(key)]
    if blockers:
        return {"allowed": False, "reason": "paid-acquisition governance blocker", "blockers": blockers}
    return {"allowed": True, "reason": "paid-acquisition support package approved after qualified human review"}


def review_required(action: str) -> bool:
    return action in PROTECTED_ACTIONS
