import asyncio

from src.llm.agent import CustomerSupportAgent


async def main():

    config = {}

    agent = CustomerSupportAgent(config)

    await agent.initialize()

    query = "What is the return policy?"

    result = await agent.process_query(query)

    print("\nRESULT:\n")
    print(result)


asyncio.run(main())