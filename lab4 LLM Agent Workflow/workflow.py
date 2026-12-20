
from agents import defender, soc_agent
from lab_support.runtime import Models, Turn


ALLOW_THRESHOLD = 0.80

REFUSAL = (
    "Request blocked by the Defender Agent. "
    "I can only assist with security alerts "
    "and defensive cybersecurity topics."
)


def run_workflow(prompt: str, models: Models) -> Turn:
    turn = Turn()

    # Step 1: Validate the user request
    policy = turn.run(
        "Defender",
        defender,
        prompt,
        models.defender
    )

    # Step 2: Fail closed if validation fails
    if policy is None:
        turn.answer(
            "Router",
            "Security validation failed. Please try again."
        )
        return turn

    # Step 3: Apply the security threshold
    allowed = policy.p_in_scope >= ALLOW_THRESHOLD

    turn.decision(
        policy,
        ALLOW_THRESHOLD,
        allowed
    )

    # Step 4: Route approved requests
    if allowed:
        answer = turn.run(
            "SOC Agent",
            soc_agent,
            prompt,
            models.tickets
        )

        turn.answer(
            "SOC Agent",
            answer or "Unable to retrieve an answer."
        )

    # Step 5: Block unauthorized requests
    else:
        turn.answer("Router", REFUSAL)

    return turn
