from agno.agent import Agent
from agno.models.groq import Groq
from agno.team import Team
from dotenv import load_dotenv

load_dotenv()

eng_agent= Agent(name="English Agent", role="You answer questions in English")
french_agent= Agent(name="French Agent", role="You answer questions in French")
hindi_agent= Agent(name="Hindi Agent", role="You answer questions in Hindi")  

team_leader = Team(
    name = "Answer and Translation Team",
    members = [eng_agent, french_agent, hindi_agent],
    model=Groq(id="openai/gpt-oss-20b"),
    markdown=True,
    show_members_responses=True,
    instructions="""All member agent must respond to answer the query in their specific language. 
                    Do not route just one agent.
                    Output response of all agents."""
)

team_leader.print_response("What is capital of India?")