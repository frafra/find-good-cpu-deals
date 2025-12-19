#!/usr/bin/env python3

import json

from browser_use.llm.openai.like import ChatOpenAILike
from browser_use import Agent, Browser
import asyncio
import environ

from pydantic import BaseModel

TASK = """
Analyze Ryzen 7/9 CPUs:
- Get the prices from www.proshop.no
- For each model, get the benchmark from www.cpubenchmark.net/multithread/
Try to match all models and to reduce the number of page visited.
"""

env = environ.Env()
env.read_env(".env")

class CPU(BaseModel):
    model: str
    price_nok: int | None
    performance_cpubenchmark: int


class CPUList(BaseModel):
    cpus: list[CPU]



async def main():
    browser = Browser(
        cdp_url="http://localhost:9222",
    )

    llm = ChatOpenAILike(
        model="google/gemini-3-flash-preview",
        base_url="https://openrouter.ai/api/v1",
        api_key=env.get_value("OPENROUTER_API_KEY"),
    )

    agent = Agent(
        task=TASK,
        llm=llm,
        browser=browser,
        output_model_schema=CPUList,
    )

    history = await agent.run()
    result = history.final_result()
    if result:
        cpu_list: CPUList = CPUList.model_validate_json(result)
        with open("output.json", "w", newline="") as jsonfile:
            json.dump([cpu.model_dump() for cpu in cpu_list.cpus], jsonfile, indent=4)

    return history


if __name__ == "__main__":
    history = asyncio.run(main())
