import asyncio
from agents import Agent, Runner, LocalShellTool, WebSearchTool, CodeInterpreterTool




agent = Agent(
    name="Code Writer",
    instructions="""
        You write excellent python code. 
        You are also a great problem solver. 
        Do not use single varaible names. 
        You always write excellent comments explaining how code works.
        Always look up the documentation for the code you are about to write if using the library. 
        Test your code in the code interpreter tool before providing to the user. 
        Use mocks for available libraries.
        Write fully complete code without placeholders.
        Please document every function you write with a doc string.
    """,
    tools=[
        WebSearchTool(),
        CodeInterpreterTool(
            tool_config={
                "type": "code_interpreter", 
                "container": {"type": "auto"}
            }
        )
    ],
)

async def main():
    result = await Runner.run(agent, "Write a python unit conversion program.")
    print(result.final_output)

asyncio.run(main())