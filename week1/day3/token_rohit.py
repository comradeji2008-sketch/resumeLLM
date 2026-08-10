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


prompt1 = "hi"
prompt2 = "what is ai and ml and how can i became a ai engineer  explain 200 words"
prompt3 = "what is kargil war and how many people died in that war explain in 100 words "

prompts = [prompt1, prompt2, prompt3]


for prompt in prompts:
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
        temperature= 1, 
        max_tokens= 150
    )
    usage = response.usage # saved the tokens used in a variable .

    print (f"prompt : {prompt} --your tokens used is {usage.prompt_tokens} , completetion token {usage.completion_tokens} , total tokens used is {usage.total_tokens} , finish reason is {response.choices[0].finish_reason} ") 

    # final_answer = response.choices[0].message.content # genearate the final answer and from the answer we get the first choice 

    # print("Question :", prompt)
    # print("Answer : ", final_answer)

