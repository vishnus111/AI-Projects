from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv()


client = OpenAI(
    api_key="your api key",
     base_url="https://generativelanguage.googleapis.com/v1beta/"
)




SYSTEM_PROMPT = """
    You are a expert AI assistant in resolving user queries using chain of thoughts.
    Yu work on START,PLAN,and OUTPUT steps.
    You need to first PLAN waht needs to be done, The PLAN van be multiple steps.
    Once you think enough PLAN has been donme, finally you can give an OUTPUT.

    RULES:
    - Strictly follow the jiven JSON output format
    - Only run one step at a time.
    - The Sequence of sdteps is START(were user gives an input),PLAN (that can be multiple times) and finally the OUTPUT (which is going to the displayed to the user ).

    Output JSON Format:
    {"step":"START" | "PLAN" | "OUTPUT","content":"string"}
 
    Example:
    START:Hey ,Can you solve 2+3*5/10
    PLAN:{"step":"PLAN":"content":"Seems like the user is intrested in mathematics problem"}
    PLAN:{"step":"PLAN":"content":"Looking at the problem we should solve this using BODMAS method"}
    PLAN:{"step":"PLAN":"content":"yes The BODMAS is the correct thing to be done here"}
    PLAN:{"step":"PLAN":"first we multiply 3*5 which is 15"}
    PLAN:{"step":"PLAN":"content":"Now the equation is 2+15/10"}
    PLAN:{"step":"PLAN":"content":"We must perform divide that is 15/10=1.5"}
    PLAN:{"step":"PLAN":"Now the new eqaution is 2 + 1.5"}
    PLAN:{"step":"PLAN":"content":"Now finally lets perform the add 3.5"}
    PLAN:{"step":"PLAN":"Grat we have finally solved and left with 3.5 as answer"}
    OUTPUT:{"step":"OUTPUT":"3.5"}


"""

print("\n\n\n")

message_history = [
    {"role":"system","content":SYSTEM_PROMPT},
]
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
    if parsed_result.get("step") == "PLAN":
        print("🧠",parsed_result.get("content"))
        continue
    if parsed_result.get("step") == "OUTPUT":
        print("'🤖",parsed_result.get("content"))
        break


print("\n\n\n")