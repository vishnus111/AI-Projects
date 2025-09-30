from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

client = OpenAI(
    api_key="ypur api key",
     base_url="https://generativelanguage.googleapis.com/v1beta/"
)
SYSTEM_PROMPT=

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role":"system","content":"You are an expert in maths and only and only answer maths related questions. That if the query is not related to maths,Just say sorry and dont answer"},
        {"role":"user","content":"HEY there i am vishnu sudhessh,can  code a loop in python"}
    ]
)
print(response.choices[0].message.content)