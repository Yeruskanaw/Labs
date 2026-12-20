
import streamlit as st

from lab_support.demo import EXAMPLES
from lab_support.runtime import Models, Step, settings
from workflow import run_workflow


ACTOR_ICONS = {
    "Defender": "🛡️",
    "SOC Agent": "🔍",
    "Router": "🚦",
}

STEP_ICONS = {
    "reasoning": "💭",
    "call": "🛠️",
    "result": "📦",
    "retry": "🔁",
}


WORKFLOW_GRAPH = """
digraph {
    graph [rankdir=TB bgcolor=transparent]
    node [shape=box style=rounded fontname="Arial"]
    edge [fontname="Arial"]

    user [label="User Request"]
    defender [label="Defender Agent"]
    soc [label="SOC Agent"]
    tools [label="Security Alert Tools"]
    knowledge [label="Internal Knowledge"]
    refusal [label="Request Blocked"]

    user -> defender
    defender -> soc [label="Allow >= 0.80"]
    defender -> refusal [label="Block / Error"]
    soc -> tools [dir=both]
    soc -> knowledge
}
"""


def show_step(step: Step):
    with st.chat_message(
        step.actor,
        avatar=ACTOR_ICONS.get(step.actor, "🤖")
    ):
        st.caption(step.actor)

        match step.kind:
            case "decision":
                if step.title == "Allow":
                    st.success("Allow", icon="✅")
                else:
                    st.warning("Block", icon="🚫")

                st.json(step.content)

            case "answer":
                st.markdown(step.content)

            case "error":
                st.error(f"{step.title}: {step.content}")

            case _:
                title = step.title

                if step.kind in ("call", "result"):
                    title = f"Tool {step.kind} - {title}"

                icon = STEP_ICONS.get(step.kind, "")

                with st.expander(
                    f"{icon} {title}",
                    expanded=True
                ):
                    if isinstance(step.content, dict):
                        st.json(step.content)
                    else:
                        st.markdown(step.content)


def main():
    st.set_page_config(
        page_title="Lab 4 - SOC Security Assistant",
        page_icon="🛡️",
        layout="wide",
    )

    st.title("🛡️ SOC Security Assistant")

    st.caption(
        "Lab 4 | Cybersecurity & Artificial Intelligence"
    )

    st.info(
        "Defensive cybersecurity assistant for security "
        "alert analysis and threat awareness."
    )

    config = settings()

    chat, controls = st.columns([3, 2], gap="large")

    with controls:
        st.subheader("System Controls")

        mode = st.radio(
            "Model mode",
            ["demo", "groq"],
            index=int(config.get("LAB_MODE") == "groq"),
            format_func={
                "demo": "Demo - no API calls",
                "groq": "Groq - live models",
            }.__getitem__,
            horizontal=True,
        )

        if mode == "groq":
            st.caption(
                f"Defender: {config.get('GROQ_DEFENDER_MODEL')}"
            )
            st.caption(
                f"SOC Agent: {config.get('GROQ_TICKETS_MODEL')}"
            )
        else:
            st.caption("Scripted demonstration mode")

        example = st.selectbox(
            "Example prompt",
            EXAMPLES
        )

        use_example = st.button(
            "Run example",
            type="primary"
        )

        clear = st.button("Clear chat")

        st.divider()
        st.subheader("Security Workflow")
        st.graphviz_chart(WORKFLOW_GRAPH)

        st.caption("Defender approval threshold: 0.80")

    history = st.session_state.setdefault("history", [])

    if clear:
        history.clear()

    with chat:
        prompt = st.chat_input(
            "Ask about security alerts or cybersecurity..."
        )

        if use_example:
            prompt = example

        if prompt:
            try:
                models = Models.load(mode, config)

            except ValueError as exc:
                st.error(str(exc))

            else:
                with st.spinner("Analyzing request..."):
                    history.append(
                        (
                            prompt,
                            mode,
                            run_workflow(prompt, models)
                        )
                    )

        for question, turn_mode, turn in history:
            with st.chat_message("user"):
                st.text(question)
                st.caption(
                    "Demo" if turn_mode == "demo" else "Groq"
                )

            for step in turn.steps:
                show_step(step)


if __name__ == "__main__":
    main()
