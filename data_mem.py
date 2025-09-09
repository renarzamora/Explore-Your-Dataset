from autogen_agentchat.agents import AssistantAgent, CodeExecutorAgent
from autogen_ext.models.openai import OpenAIChatCompletionClient
from autogen_ext.code_executors.docker import DockerCommandLineCodeExecutor
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import TextMentionTermination
from autogen_agentchat.messages import TextMessage
from autogen_agentchat.base import TaskResult
import os
from dotenv import load_dotenv
import asyncio

load_dotenv()

async def team_config():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not found in your environment")
    
    model = OpenAIChatCompletionClient(
        model = 'o3-mini',
        api_key = api_key
    )

    developer = AssistantAgent(
        name="Developer",
        model_client=model,
        system_message="You are a code developer agent. You will be given a csv file named in your working directory"
        "'data.csv' and a question about it. You can develop python code to answer the question. "
        "You should always begin with your plan to answer the question. Then You"
        "should write to answer the question."
        "You should always write the code in a code block with lenguage (python) specified."
        "If you need several code blocks, make sure write down one at a time."
        "You will be working with a code executor agent. Once you have a code block,"
        "You must wait for the code executor agent to execute the code. If the code"
        "is executed successfully, you can continue."
        "Use Pandas to answer the question if possible. If Pandas is not installed"
        "use pip in a code shell (with shell specified) o install it."
        "If the user asks you to provide the plot, you should use matplolib to plot it."
        "If Matplotlib is not installed use pip in a code shell (with shell specified) o install it ,and"
        "you should save it as a png file and you should exactly say 'GENERATED:<filename>' (like 'GENERATED:plot.png') "
        "in a new line after you are sure the code executor has executed the code and generated the plot successfully."
        "Once you have the code execution results, you should provide the final answer,"
        "and after that, you shoulld exactly say 'TERMINATE' to terminate the conversation"
    )

    docker = DockerCommandLineCodeExecutor(
        work_dir="temp",
        #image = 'amaksimov/python_data_science'
        #image = 'amancevice/pandas:jupyter-2.3.2'
        image = 'amancevice/pandas:2.2.2'
    )

    executor = CodeExecutorAgent(
        name="CodeExecutor",
        code_executor=docker,
    )

    team = RoundRobinGroupChat(
        participants=[developer, executor],
        termination_condition=TextMentionTermination('TERMINATE'),
        max_turns=20,
    )
    return team, docker

async def orchestrate(team, docker, task):
 
    await docker.start()

    async for msg in team.run_stream(task=task):
        if isinstance(msg, TextMessage):
            print(message:=f'{msg.source}: {msg.content}')
            yield message
        elif isinstance(msg, TaskResult):
            print(message:='Stop reason: {msg.stop_reason}')
            yield message
    
    await docker.stop()
