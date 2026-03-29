import os
from openai import OpenAI
from models import Action

# These must be set in your Environment/HF Space
client = OpenAI(
    base_url=os.getenv("API_BASE_URL"), 
    api_key=os.getenv("HF_TOKEN")
)
MODEL = os.getenv("MODEL_NAME")

def run_baseline():
    # 1. Reset Env
    print("Resetting environment...")
    
    # 2. Logic to call your FastAPI /step and /reset 
    # (In a real scenario, use 'requests' to hit localhost:7860)
    
    # 3. Simulate Agent Decision
    print(f"Agent using model {MODEL} to solve task...")
    # Logic to parse LLM response into the 'Action' model
    
if __name__ == "__main__":
    run_baseline()