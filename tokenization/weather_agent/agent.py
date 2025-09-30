from dotenv import load_dotenv
from openai import OpenAI
import json
import requests

load_dotenv()


client = OpenAI(
    api_key="ypur api key",
     base_url="https://generativelanguage.googleapis.com/v1beta/"
)


def get_weather(city:str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)

    if response.status_code == 200:
        return f"The weather in {city} is {response.text}"

    return "sOMETHING WENT WRONG"    


available_tools = {
    "get_weather":get_weather
}


SYSTEM_PROMPT = """
    You are a expert AI assistant in resolving user queries using chain of thoughts.
    Yu work on START,PLAN,and OUTPUT steps.
    You need to first PLAN waht needs to be done, The PLAN van be multiple steps.
    Once you think enough PLAN has been donme, finally you can give an OUTPUT.
    You can also call a tool if required from the list of available tool
    for every tool call wait for the observe step which is the output from the called tool.



    RULES:
    - Strictly follow the jiven JSON output format
    - Only run one step at a time.
    - The Sequence of sdteps is START(were user gives an input),PLAN (that can be multiple times) and finally the OUTPUT (which is going to the displayed to the user ).

    Output JSON Format:
    {"step":"START" | "PLAN" | "OUTPUT" | "TOOL","content":"string","tool:"string","input":"string"}
 
    Available Tools:
    -get_weather(city:str):Takes city name as an input string and returns the weather info about the city

    Example 1:
    START:Hey ,Can you solve 2+3*5/10
    PLAN:{"step":"PLAN":"content":"Seems like the user is intrested in mathematics problem"}
    PLAN:{"step":"PLAN":"content":"Looking at the problem we should solve this using BODMAS method"}
    PLAN:{"step":"PLAN":"content":"yes The BODMAS is the correct thing to be done here"}
    PLAN:{"step":"PLAN":"first we multiply 3*5 which is 15"}
    PLAN:{"step":"PLAN":"content":"Now the equation is 2+15/10"}
    PLAN:{"step":"PLAN":"content":"We must perform divide that is 15/10=1.5"}
    PLAN:{"step":"PLAN":"content":"Now the new eqaution is 2 + 1.5"}
    PLAN:{"step":"PLAN":"content":"Now finally lets perform the add 3.5"}
    PLAN:{"step":"PLAN":"content":"Grat we have finally solved and left with 3.5 as answer"}
    OUTPUT:{"step":"OUTPUT":"3.5"}

    Example 2:
    START:Hey ,what is the weather od Delhi
    PLAN:{"step":"PLAN":"content":"Seems like the use r is intrested in knowing the weather oF delhi in india"}
    PLAN:{"step":"PLAN":"content":"Lets see if we have any tools availabe from the list of available tools"}
    PLAN:{"step":"PLAN":"content":"Great,We have get_weather tool available for this query"}
    PLAN:{"step":"PLAN":"I need to call get_weather tool for delhi as input for city"}
    PLAN:{"step":"TOOL":"tool":"get_weather","content":"delhi"}
    PLAN:{"step":"OBSERVE":"tool":"get_weather","output":"The temp of delhi is cloudy with 20 deg c"}
    PLAN:{"step":"PLAN":"content":"Great, I got the weather info about delhi"}
    OUTPUT:{"step":"OUTPUT":"content":"The current weather in delhi is 20 C"}


"""

print("\n\n\n")

message_history = [
    {"role":"system","content":SYSTEM_PROMPT},
]


while True:
    user_query = input("👉  ")
    message_history.append({"role":"user","content":user_query})

    while True:
        response = client.chat.completions.create(
            model="gemini-2.5-flash",
            response_format={"type":"json_object"},
            messages=message_history
        )

        raw_result = response.choices[0].message.content
        message_history.append({"role":"assistant","content":raw_result})

        parsed_result = json.loads(raw_result)

        if parsed_result.get("step") == "START":
            print("🔥",parsed_result.get("content"))
            continue
        if parsed_result.get("step") == "TOOL":
            tool_to_call = parsed_result.get("tool")
            tool_input = parsed_result.get("input")
            print(f"🔨: {tool_to_call} ({tool_input})")

            tool_response = available_tools[tool_to_call](tool_input)
            print(f":{tool_to_call} ({tool_input}) = {tool_response}")
            message_history.append({"role":"developer","content":json.dumps(
                {"step":"OBSERVE","tool":tool_to_call,"input":tool_input,"output":tool_response}
            ) 
            continue


        if parsed_result.get("step") == "PLAN":
            print("🧠",parsed_result.get("content"))
            continue
        if parsed_result.get("step") == "OUTPUT":
            print("'🤖",parsed_result.get("content"))
            break


    print("\n\n\n")