import os
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

GOOGLE_APPLICATION_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
if GOOGLE_APPLICATION_CREDENTIALS:
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GOOGLE_APPLICATION_CREDENTIALS

from google.cloud import aiplatform

PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION = os.getenv("LOCATION_FOR_CLOUDE", "us-east5")

if not PROJECT_ID:
    raise ValueError("PROJECT_ID environment variable is required.")

# Initialize Vertex AI
aiplatform.init(project=PROJECT_ID, location=LOCATION)

def test_model(model_name):
    """Test if a model is available"""
    try:
        from vertexai.generative_models import GenerativeModel
        model = GenerativeModel(model_name)
        response = model.generate_content("Say hello in one sentence.")
        print(f"✅ {model_name}: {response.text}")
        return True
    except Exception as e:
        print(f"❌ {model_name}: {str(e)}")
        return False

if __name__ == "__main__":
    # Test different Claude models
    claude_models = [
        "publishers/anthropic/models/claude-3-5-sonnet",
        "publishers/anthropic/models/claude-3-opus",
        "publishers/anthropic/models/claude-3-sonnet",
        "publishers/anthropic/models/claude-3-haiku",
        "publishers/anthropic/models/claude-opus-4-1"
    ]
    
    print("Testing Claude models...")
    working_models = []
    
    for model in claude_models:
        if test_model(model):
            working_models.append(model)
    
    print(f"\nWorking models: {working_models}") 