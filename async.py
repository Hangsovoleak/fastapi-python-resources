
from rich import print
import asyncio 
import time

async def endpoint(route: str) -> str:
    print(f">> handling {route}")
    
    # emulate database delay
    await asyncio.sleep(1)
    
    print(f"<< response {route}")
    return route

    
async def server():
    # run test requests
    tests = (
        "GET /shipment?id=1",
        "PATCH /shipment?id=4",
        "GET /shipment?id=3",
    )
    
    start = time.perf_counter() # 11:50
    
    async with asyncio.TaskGroup() as task_group:
        tasks = [
            task_group.create_task(endpoint(route))
            for route in tests
        ]
        print(tasks[0])
    
    
    # requests = [
    #     asyncio.create_task(endpoint(route))
    #     for route in tests
    # ]
    
    # done, pending = await asyncio.wait(requests)
    
    
    # for task in done:
    #     # asyncio.run
        
    #     print("Result: ", task.result())
        
    end = time.perf_counter() # 11:52
    print(f"Time taken: {end - start:.2f}s")
    
# run server
asyncio.run(
    server()
)
