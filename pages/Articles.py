import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI
from services.wordpress import publish_draft, upload_media

load_dotenv()
load_dotenv()


def extract_section(content, section_name, next_section=None):
    lines = content.splitlines()
    start_index = None
    end_index = len(lines)

    target_section = section_name.strip().upper()
    target_next_section = (
        next_section.strip().upper() if next_section else None
    )

    for index, line in enumerate(lines):
        clean_line = line.strip().lstrip("#").strip().upper()

        if start_index is None and clean_line == target_section:
            start_index = index + 1
            continue

        if (
            start_index is not None
            and target_next_section
            and clean_line == target_next_section
        ):
            end_index = index
            break

    if start_index is None:
        return ""

    return "\n".join(lines[start_index:end_index]).strip()


st.set_page_config(
    page_title="AI Article Generator",
    page_icon="📝",
    layout="wide",
)

st.title("📝 AI Article Generator")
st.caption("Generate a complete article package for the NordSparkAI Knowledge Hub.")
import streamlit as st
import os

api_key = st.secrets.get("OPENAI_API_KEY", os.getenv("OPENAI_API_KEY"))

st.write("API Key Loaded:", bool(api_key))
if api_key:
    st.write("Starts with:", api_key[:7])

if not api_key:
    st.error("OpenAI API key is missing from the .env file.")
    st.stop()

client = OpenAI(api_key=api_key)

with st.sidebar:
    st.header("Article Settings")

    audience = st.selectbox(
        "Target audience",
        [
            "Beginners",
            "Business professionals",
            "IT professionals",
            "Small businesses",
            "General audience",
        ],
    )

    tone = st.selectbox(
        "Writing tone",
        [
            "Professional and easy to understand",
            "Educational",
            "Conversational",
            "Thought leadership",
        ],
    )

    article_length = st.selectbox(
        "Article length",
        [
            "Short: 700–900 words",
            "Medium: 1,000–1,300 words",
            "Long: 1,500–1,800 words",
        ],
        index=1,
    )

topic = st.text_input(
    "Article topic",
    placeholder="Example: What Are AI Agents? A Beginner's Guide",
)

keywords = st.text_input(
    "SEO keywords",
    placeholder="Example: AI Agents, Artificial Intelligence, AI Automation",
)

additional_notes = st.text_area(
    "Additional instructions",
    placeholder="Include practical examples, benefits, limitations and five FAQs.",
    height=140,
)
uploaded_image = st.file_uploader(
    "Upload featured image",
    type=["png", "jpg", "jpeg", "webp"],
)
if st.button(
    "🚀 Generate Article",
    type="primary",
    use_container_width=True,
):
    if uploaded_image:
        st.image(
            uploaded_image,
            caption="Featured Image",
            use_container_width=True,
        )
    if not topic.strip():
        st.error("Please enter an article topic.")
    else:
        prompt = f"""
Create a complete publishing package for the NordSparkAI Knowledge Hub.

Topic:
{topic}

Audience:
{audience}

Writing tone:
{tone}

Article length:
{article_length}

SEO keywords:
{keywords}

Additional instructions:
{additional_notes}

Return the response in EXACTLY this format.

# ARTICLE TITLE

# SEO TITLE

# META DESCRIPTION

# URL SLUG

# SHORT CARD DESCRIPTION

# ARTICLE

# LINKEDIN COMPANY POST

# LINKEDIN PERSONAL POST

# IMAGE PROMPT

Requirements:

- Write an original article.
- Use Markdown headings.
- Explain concepts clearly.
- Include practical business examples.
- Include benefits.
- Include limitations.
- Include 5 FAQs.
- End with a conclusion.
- Do not mention AI generated.
"""

        try:
            with st.spinner("Generating the article package..."):
                response = client.responses.create(
                    model="gpt-5",
                    input=prompt,
                )

            st.session_state.article_package = response.output_text
            st.success("Article generated successfully.")

        except Exception as error:
            st.error(f"Article generation failed: {error}")

if "article_package" in st.session_state:
    article_title = extract_section(
        st.session_state.article_package,
        "ARTICLE TITLE",
        "SEO TITLE"
    )

    st.subheader("📝 Article Title")
    st.write(article_title)
    st.divider()
    st.subheader("Review and edit")
    edited_content = st.text_area(
            "Generated article package",
            value=st.session_state.article_package,
            height=850,
        )
    st.session_state.article_package = edited_content
    col1, col2 = st.columns(2)

    with col1:
            st.download_button(
                "⬇️ Download Article",
                data=edited_content,
                file_name="nordsparkai-article.txt",
                mime="text/plain",
                use_container_width=True,
            )
if st.button("🚀 Publish to WordPress Draft", use_container_width=True):
    article_body = extract_section(
        edited_content,
        "ARTICLE",
        "LINKEDIN COMPANY POST"
    )

    st.subheader("Extracted Article")
    st.text_area(
        "Article Body",
        article_body,
        height=300
    )
    featured_media = None

    if uploaded_image:
        ok, media = upload_media(uploaded_image)
        if ok:
            featured_media = media["id"]
        else:
            st.error(f"Image upload failed: {media}")

    success, result = publish_draft(
        title=article_title,
        content=article_body,
        excerpt=extract_section(
            edited_content,
            "SHORT CARD DESCRIPTION",
            "ARTICLE"
        ),
        slug=extract_section(
            edited_content,
            "URL SLUG",
            "SHORT CARD DESCRIPTION"
        ),
        featured_media=featured_media,
    )
    if success:
        st.success("✅ Draft published to WordPress successfully!")

    else:
        st.error(result)
    with col2:
            if st.button(
                "🗑️ Clear Article",
                use_container_width=True,
            ):
                del st.session_state.article_package
                st.rerun()