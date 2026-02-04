from agno.agent import Agent
from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.tools.yfinance import YFinanceTools

load_dotenv()

agent = Agent(model=Groq(id="llama-3.3-70b-versatile"), tools=[YFinanceTools()], instructions="Você é um analista financeiro especializado em cotações de ações.", debug_mode=True)

agent.print_response("Qual a cotação da APPLE atual?")