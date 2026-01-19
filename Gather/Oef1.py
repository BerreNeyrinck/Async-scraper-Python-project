import asyncio
import random
async def generate_random_number(x, n):
    await asyncio.sleep(random.randint(0,n)) 
    return f"Willekeurig getal {x} is {random.randint(0, n)}"

async def wait_max_n_seconds_for_max_number(n):
    tasks = [generate_random_number(x, n) for x in range(1, 21)]
    results = await asyncio.gather(*tasks)  
    for result in results:
        print(result)

asyncio.run(wait_max_n_seconds_for_max_number(10))