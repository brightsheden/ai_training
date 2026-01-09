import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
api_key = os.getenv("OPENAI_API_KEY")
openai = OpenAI()

system_prompt = "You are a Email expert writer with 5 years of experience in generating effective emails subject lines based on the content of the email. generate subject lines for the content provided."
user_prompt = """
   A user has submitted a task proof. Please review at: https://adgigpay.com.ng/edittaskproof/42021

          """
messages = [
    {
        "role":"user", "content":user_prompt
    },
      {
        "role":"system", "content":system_prompt
    }
]





response = openai.chat.completions.create(
    model="gpt-4.1-nano",
    messages=messages
)
print(response.choices[0].message.content)