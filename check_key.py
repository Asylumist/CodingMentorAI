from dotenv import load_dotenv
import os

print("Current folder:", os.getcwd())

loaded = load_dotenv()

print("Loaded:", loaded)
print("API Key:", os.getenv("GOOGLE_API_KEY"))