import asyncio

async def main():
    print('Hello ...')
    await asyncio.sleep()
    print('... World!')

asyncio.run(main())