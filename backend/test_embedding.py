import asyncio

from app.ai.manager import AIManager


async def main():

    ai = AIManager()

    embedding = await ai.generate_embedding(
        "Hello Poovi"
    )

    print(len(embedding))

    print(embedding[:10])


asyncio.run(main())