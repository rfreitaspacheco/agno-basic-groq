from agno.os import AgentOS
from agno.agent import Agent
# from agno.db.sqlite import SqliteDb
from agno.models.openai import OpenAIChat


import os
from dotenv import load_dotenv
load_dotenv()

assistant = Agent(
    name="Assistant",
    model=OpenAIChat(id="gpt-4.1-mini", api_key=os.getenv("OPENAI_API_KEY")),
    # db=SqliteDb(db_file="agno.db"),
    instructions=["you are a helpful assistant."],
    markdown=True,
)

agent_os = AgentOS(
   id="my_os",
   agents=[assistant],
   description="A simple assistant OS.",
)
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="my_os:app", reload=True)