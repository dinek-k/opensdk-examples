from rich.console import Console
from dotenv import load_dotenv
from openai import OpenAI

import json
import os
import asyncio
from agents import Agent, Runner, trace, function_tool

load_dotenv(override=True)
openai_api_key = os.getenv('OPENAI_API_KEY')

openai = OpenAI()
todos = []
completed = []

def show(text: str):
    try:
        Console().print(text)
    except Exception as e:
        print(f"Error: {e}")


def get_todo_report() -> str:
    result = ""
    for index, todo in enumerate(todos):
        if completed[index]:
            result += f"Todo #{index+1}[green][strike]{todo}[/strike][/green]\n"
        else:
            result += f"Todo #{index+1} {todo}\n"
    show(result)
    return result

get_todo_report()

def create_todo(descriptions: list[str]) -> str:
    todos.extend(descriptions)
    completed.extend([False] * len(descriptions))
    return get_todo_report()

def mark_complete(index: int, completion_notes: str) -> str:
   if 1<= index <= len(todos):
       completed[index-1] = True
   else:
        return "No todos at this index."
   Console().print(completion_notes)
   return get_todo_report()





create_todo_json = {
    "name": "create_todo",
    "description": "Add new todos from a a lost of descriptions and return the full list",
    "parameters": {
        "type": "object",
        "properties": {
            "descriptions": {
                "type": 'array',
                "items": {
                    "type": 'string',
                },
                "title": "descriptions",
            }
        },
        "required": ["descriptions"],
        "additionalProperties": False
    }
}


mark_complete_json = {
    "name": "mark_complete",
    "description": "Mark complete the todo at the given position (starting from 1) and return the full list",
    "parameters": {
        'properties': {
            "index": {
                "type": "integer",
                "title": "index",
                "description": "The 1-based index of the todo to mark as complete"
            },
            "completion_notes": {
                "type": "string",
                "title": "completion_notes",
                "description": "Notes about how you completed the tool in rich console markup"
            }
        },
        "required": ["index", "completion_notes"],
        "type": "object",
        "additionalProperties": False
    }
}

tools = [{"type": "function", "function": create_todo_json}, {"type": "function", "function": mark_complete_json}]

def handle_tool_call(tool_calls):
    results = []
    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)
        print(f"Tool call: {tool_name} with args {arguments}")
        tool = globals().get(tool_name)
        tool_result = tool(**arguments) if tool else {}
        results.append({"role": "tool", "content": json.dumps(tool_result), "tool_call_id": tool_call.id})
    return results


def loop(messages):
    done= False
    while not done:
        response = openai.chat.completions.create(
            model="gpt-5.2",
            messages=messages,
            tools=tools
        )

        finish_reason = response.choices[0].finish_reason
        if finish_reason == "tool_calls":
            message = response.choices[0].message
            tool_call = message.tool_calls
            results = handle_tool_call(tool_call)
            messages.append(message)
            messages.extend(results)
        else:
            done = True
        show(response.choices[0].message.content)

system_message = """
You are given a problem to solve, by using your todo tools to plan a list of steps, then carry out each step in turn. Now use the todo list tools, create a plan, carry out the steps, and reply with the solution.
If any quantity isnt provided in the question, then include a step to come up with reasonable eastimate.
Provide your solution in rich console markup without code blocks. 
Do not ask the user questions or clarification; respond only with your answer after using your tools. 
"""
user_message = """
A train leaves boston at 2:00pm traveling at 60mph. Another train leaves new york at 3:00pm traveling at 80mph.
At what time do the two trains pass each other?
"""

messages = [
    {"role": "system", "content": system_message},
    {"role": "user", "content": user_message}
]


todos, completed = [], []
loop(messages)

