import asyncio
counter = 0

async def wait(delay, func):
    await asyncio.sleep(delay)
    print(func)

async def main(counter):
    await wait(2, counter+1)
    await wait(3, "IK BEN NUMMER TWEE")
    await wait(5, "IK BEN NUMEMR DRIE")


asyncio.run(main(counter))
