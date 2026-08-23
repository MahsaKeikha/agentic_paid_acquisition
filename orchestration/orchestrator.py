from AGENTS import audience_agent, budget_agent, creative_agent, measurement_agent, review_agent
from safety.policy import authorize


def run(case: dict) -> dict:
    result = {
        "audience": audience_agent.run(case),
        "creative": creative_agent.run(case),
        "budget": budget_agent.run(case),
        "measurement": measurement_agent.run(case),
        "review": review_agent.run(case),
    }
    governance = authorize("release_support_package", case.get("governance", {}))
    result["governance"] = governance
    result["released"] = governance["allowed"]
    return result
