import asyncio
from client.agent import run_agent

question = """
Find research on LLM agents,
explain simply,
and calculate (5 * 6) + 10
"""

asyncio.run(run_agent(question))
