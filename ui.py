import streamlit as st
from youtube_analyzer import build_youtube_agent

st.set_page_config(
    page_title = "Youtube video analyzer",
    layout="centered"
)

st.title("AI Youtube Video Analyzer")

@st.cache_resource
def get_agent():
    return build_youtube_agent()

agent = get_agent()

#input box
video_url = st.text_input("Enter Youtube Video Link")     #the ip will be stored in form of string
button = st.button("Analyze Video")              #true/false value. click kiya toh true, else false

if video_url and button:
    with st.spinner("Analyzing video ...."):
        response = agent.run(
            f"Analyse the video: {video_url}"
        )

    st.markdown("Analysis report of the video is:")
    st.markdown(response.content)




#to run: python -m streamlit run ui.py