import asyncio

from chains.research_pipeline import pipeline


async def main():

    query = "Latest AI agent frameworks in 2026"

    result = await pipeline.ainvoke(query)

    print("\nFINAL RESULT:\n")

    print(result)


asyncio.run(main())