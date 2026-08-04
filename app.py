import streamlit as st

st.set_page_config(
    page_title="NordSparkAI Content Studio",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("NordSparkAI Content Studio")
st.caption("Create, manage, optimize, and publish AI-powered content.")

st.divider()

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Total Articles", "1")

with col2:
    st.metric("Drafts", "1")

with col3:
    st.metric("Published", "0")

with col4:
    st.metric("Scheduled", "0")

st.subheader("Quick Actions")

action1, action2, action3 = st.columns(3)

with action1:
    if st.button("📝 Create New Article", use_container_width=True):
        st.switch_page("pages/Articles.py")

with action2:
    if st.button("💼 Create LinkedIn Post", use_container_width=True):
        st.switch_page("pages/LinkedIn.py")

with action3:
    if st.button("🌐 WordPress Publisher", use_container_width=True):
        st.switch_page("pages/WordPress.py")

st.subheader("Welcome")

st.write(
    """
    NordSparkAI Content Studio helps you create and manage:

    - AI-generated articles
    - SEO titles and meta descriptions
    - LinkedIn company and personal posts
    - WordPress drafts and publishing
    - Article storage and content planning

    Use the navigation menu on the left to open a module.
    """
)