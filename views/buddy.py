"""Display independent Brew Buddy turns."""
import math

import streamlit as st

import optimized


def submit(question):
    st.session_state.pending = question


def ask():
    submit(st.session_state.question)


def response(question):
    """Keep provider failures and configuration details out of the transcript."""
    try:
        result = optimized.answer(question)
        if (isinstance(result["answer"], str) and result["answer"].strip()
                and all(type(result[key]) is int and result[key] >= 0
                        for key in ("input_tokens", "output_tokens"))
                and math.isfinite(result["latency_s"]) and result["latency_s"] >= 0):
            return result
    except Exception:
        # Provider exceptions can contain sensitive request details.
        return None
    return None


def show_answer(result):
    with st.chat_message("assistant", avatar=":material/coffee:", width="content"):
        if not result:
            st.warning("I couldn't get an answer. Please try again later or "
                       "contact Daily Brew support with your question.")
            return
        st.text(result["answer"])
        with st.expander("Response details", icon=":material/data_usage:"):
            local = result["input_tokens"] == result["output_tokens"] == 0
            scope = "Rule-based · Local routing" if local else "Gemini · LLM call only"
            st.caption(f"{scope} · {result['latency_s']:.6f} s · "
                       f"{result['input_tokens']} input tokens · "
                       f"{result['output_tokens']} billable output tokens")


def render():
    state = st.session_state
    history = state.setdefault("history", [])
    with st.container(key="conversation"):
        with st.container(horizontal=True, vertical_alignment="center"):
            st.title("Brew Buddy", anchor=False, width="stretch")
            if st.button("Clear conversation", disabled=not history,
                         icon=":material/restart_alt:"):
                history.clear()
                state.pop("pending", None)
                st.rerun()
        st.caption("Daily Brew coffee and delivery help · Each question stands alone.")
        if not history:
            with st.container(key="welcome"):
                st.header(":material/coffee: What can I help you with?", anchor=False)
                st.write("Ask about our coffee, brewing tips or delivery.")
            with st.container(key="starters"):
                st.subheader("Try a question", anchor=False)
                starters = ["Where is my order?", "How should I store cold brew?",
                            "What does the Classic Cold Brew 6-pack cost?"]
                icons = ("local_shipping", "kitchen", "sell")
                for col, prompt, icon in zip(st.columns(3), starters, icons):
                    col.button(prompt, on_click=submit, args=(prompt,),
                               icon=f":material/{icon}:", width="stretch", wrap=True)
        st.caption(":material/info: For order checks, contact support with your "
                   "order ID. This chat cannot look up orders or transfer you.")
        for index, (question, result) in enumerate(history):
            with st.container(key=f"customer_{index}"):
                st.chat_message("user", avatar=":material/person:", width="content").text(question)
            show_answer(result)
    st.chat_input("Ask about Daily Brew", key="question", on_submit=ask)
    # Consume the event before any provider work, even if another rerun starts.
    question = state.pop("pending", None)
    if question is not None:
        if not question.strip():
            st.info("Please enter a question.")
            return
        st.chat_message("user", avatar=":material/person:", width="content").text(question)
        with st.spinner("Checking your question…"):
            result = response(question.strip())
        history.append((question, result))
        st.rerun()
