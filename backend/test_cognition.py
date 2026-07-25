import asyncio

from app.engines.cognition.analyzer import CognitiveAnalyzer


async def main():

    analyzer = CognitiveAnalyzer()

    result = await analyzer.analyze(
        "I want to become one of the greatest CEOs in the world."
    )

    print(result.model_dump_json(indent=4))


asyncio.run(main())