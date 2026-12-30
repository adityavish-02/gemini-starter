from google import genai
import os

client= genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

response= client.models.generate_content(
    model="gemini-4-helium",
    contents="Create a 30 day plan for me to learn Python",
    config={
        "thinking_config":{
            "thinking_budget":1024,
            "include_thoughts":True
        }
    }
)

print(response.text)

for part in response.candidates[0].content.parts:
    if part.thought:
        print("Thought Summary")
        print(part.text)