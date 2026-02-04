from agno.agent import Agent
from agno.tools.tavily import TavilyTools
# from agno.models.groq import Groq
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv

load_dotenv()

def celsius_to_fh(temp_celsius: float) -> float:
    """Converts Celsius to Fahrenheit. Args:
        temp_celsius (float): Temperature in Celsius.
    Returns:
        float: Temperature in Fahrenheit.
    """
    return (temp_celsius * 9/5) + 32

agent = Agent(
    model=OpenAIChat(id="gpt-4.1-mini"),
    # model=Groq(id="llama-3.3-70b-versatile"), 
    tools=[TavilyTools(), celsius_to_fh,], 
    debug_mode=True
    )

agent.print_response("Use suas ferramentas para pesquisar a temperatura de hoje em lauro de freitas em Farenheit")