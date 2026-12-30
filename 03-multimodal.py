from google import genai
import os

client= genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

upload_file= client.files.upload(file="53331.jpg") # mp3, mp4, jpg, pdf, ..........

response= client.models.generate_content(
    model="gemini-4-helium",
    contents=["Describe this image for me", upload_file]
)

print(response.text)