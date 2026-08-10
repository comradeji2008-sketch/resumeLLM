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

from pydantic import BaseModel

class ticket(BaseModel):
    name :str
    email:str
    issue:str
    phone_no:int 

schema = ticket.model_json_schema()
response_format = {
    "type": "json_object" 

}
system_prompt = f""""" 
Extract the personal information from the ticket strictly based on this scheama  and give me in json format.
{schema}
"""

messages_system = {
    "role": "system", 
    "content" : system_prompt
}

text = "Hello my name is Rohit . I recently bought an iphone which is not working at all . My address is delh. My email is adc@gmail.com . My number is 6736736373 . "

prompt = f"""This is customer ticket . Please extract the prsonal information from this {text}

"""



message = {
        "role": role,
        "content": prompt
    }
messages = [ messages_system, message]

response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature= 2, 
        max_tokens= 150,
        response_format=response_format
    )    

final_answer = response.choices[0].message.content
print (final_answer)

#aage wala admi yese data to acces krega 

import json
raw_json = final_answer

data_files = json.loads(raw_json)
ticket = ticket(**data_files)

print (ticket.name )
print (ticket.email)

#home work 