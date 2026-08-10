import os 
from pathlib import Path
from pickle import load
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client=Groq(api_key=my_api_key)

model = "llama-3.3-70b-versatile"
role="user"
prompt="suggest me a name for a gaming chanel"

message_system = {
    "role" : "system",
    "content" : " you're an supportive human  "
}


message = {
    "role": role,
    "content": prompt
}
messages = [message_system, message]

response = client.chat.completions.create(
    model=model,
    messages=messages,
    temperature= 2
)

final_answer = response.choices[0].message.content # genearate the final answer and from the answer we get the first choice 

print(final_answer)
