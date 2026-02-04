from agno.agent import Agent
from agno.models.openai import OpenAIChat
from dotenv import load_dotenv
from agno.tools.yfinance import YFinanceTools
from agno.db.sqlite import SqliteDb

import os

load_dotenv()

try:
    db = SqliteDb(db_file="tmp/data.db")
except Exception as e:
    print("Warning: could not initialize SqliteDb, continuing without DB:", e)
    db = None

agent = Agent(
    name="Assistant",
    model=OpenAIChat(id="gpt-4.1-mini", api_key=os.getenv("OPENAI_API_KEY")),
    tools=[YFinanceTools()],
    instructions=["Você é um analista financeiro especializado em ações brasileiras e tem vários clientes. Lembre-se de cada cliente tem seu próprio histórico de conversas e preferências. Use tabelas para mostrar a informação final. Não inclua nenhum outro texto além da tabela."],
    db= db,
    add_history_to_context=True,
    num_history_runs=3,
    enable_user_memories=True,
    add_memories_to_context=True,
    enable_agentic_memory= True,
)
    

agent.print_response("Olá, prefiro as respostas em formato de tabelas, gosto de poucas informações", session_id="petrobras_session", user_id="analista_petrobras")
agent.print_response("Olá, prefiro respostas em texto , gosto de muitos detalhes", session_id="vale_session", user_id="analista_vale")

agent.print_response("Qual a cotação da Petrobras?", session_id="petrobras_session", user_id="analista_petrobras")
agent.print_response("Qual a cotação da Vale?", session_id="vale_session", user_id="analista_vale")
# agent.print_response("Mostre uma tabela com as cotações da Petrobras e da Vale.", session_id="petrobras_session", user_id="analista_petrobras", merge_sessions=["vale_session"])
