"""Local Daily Brew workspace."""
from pathlib import Path

import streamlit as st

from views import analytics, buddy, desk

st.set_page_config(page_title="Daily Brew", page_icon=":material/coffee:", layout="wide")
st.html(Path(__file__).parent / "views" / "theme.css")
sections = {
    "Brew Buddy": buddy.render,
    "Support Desk": desk.render,
    "Performance Analytics": analytics.render,
}
icons = dict(zip(sections, ("forum", "support_agent", "monitoring")))
with st.sidebar:
    st.header(":material/coffee: Daily Brew", anchor=False)
    st.caption("SUPPORT WORKSPACE")
    section = st.radio("Workspace", list(sections), label_visibility="collapsed", width="stretch",
                       format_func=lambda name: f":material/{icons[name]}:  {name}")
    with st.container(key="local_notice"):
        st.caption(":material/laptop_windows: Local demo · No access controls")

sections[section]()
