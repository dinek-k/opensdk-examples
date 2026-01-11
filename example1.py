import datetime
from dotenv import load_dotenv
import os
from agents import Agent, Runner, trace

load_dotenv()

openai_api_key = os.getenv('OPENAI_API_KEY')

agent = Agent(name="stock_analysis_agent", instructions="Analyze stock market trends and provide investment advice.", model="gpt-5-mini")

with trace(f"Agent run at: {datetime.datetime.now()}"):
    response = Runner.run_sync(agent,"What are the current trends in the stock market for technology stocks?")
    print(response) 