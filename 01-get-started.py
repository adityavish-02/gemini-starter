from google import genai
import os

client= genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# response= client.models.generate_content(
#     model="gemini-4-helium",
#     contents="Why is the sky blue?"
# )

response= client.models.generate_content_stream(
    model="gemini-4-helium",
    contents="Why is the sky blue?"
)

for stream in response:
    print(stream.text)