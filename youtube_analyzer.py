from agno.agent import Agent
from agno.tools.youtube import YouTubeTools
from agno.models.groq import Groq
from dotenv import load_dotenv

load_dotenv()

def build_youtube_agent():
    return Agent(
    name = "Answer and Translation Team",
    model=Groq(id="openai/gpt-oss-20b"),
    markdown=True,
    tools=[YouTubeTools()],
    description="You are a YouTube agent. Obtain the captions of a YouTube video and answer questions.",
)

#agent.print_response("Summarize this video https://www.youtube.com/watch?v=JkaxUblCGz0", markdown=True)
