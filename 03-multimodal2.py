from google import genai
from google.genai import types
import os

# Inline = Send the actual file with the question.
# File upload = Store the file on Google's server first, then send its reference with the question.

client= genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

with open("53331.jpg","rb") as f:
    image_bytes= f.read()

image= types.Part.from_bytes(data=image_bytes, mime_type="image/jpeg")

response= client.models.generate_content(
    model="gemini-4-helium",
    contents=["Describe this image for me", image]
)

print(response.text)