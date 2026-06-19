import streamlit as st
from summarizer import summarize_video

st.title("🎥 YouTube Video Summarizer")
st.caption("⚡ Repeated summaries are cached for faster performance.")

@st.cache_data(ttl=3600)
def cached_summary(url, style):
  return summarize_video(url, style)


url = st.text_input("Paste a Youtube URL : ")

style = st.selectbox(
  "Summary Style",
  [
    "Bullet Points",
    "Time Stamped",
    "Detailed Notes",
    "Study Notes",
    "ELI5",
    "Blog Post"
  ]
)


if st.button("Summarize"):
  try:
    with st.spinner("Summarizing video...."):
      if not url:
        st.warning("Please enter a Youtube URL.")
        st.stop()
      summary = cached_summary(url, style)

    st.success("Summary generated successfully!")
    with st.expander("Summary",expanded=True):
      st.markdown(summary)

    st.download_button(
      label="Download Summary",
      data=summary or "",
      file_name="summary.md",
      mime="text/markdown"
    )

    if st.button("Clear Cache"):
      st.cache_data.clear()
      st.success("Cache cleared!")

  except Exception as e:
    st.error(str(e))