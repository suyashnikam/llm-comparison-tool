import os
from dotenv import load_dotenv

# Load environment variables from .env if present
load_dotenv()

GOOGLE_APPLICATION_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
if GOOGLE_APPLICATION_CREDENTIALS:
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GOOGLE_APPLICATION_CREDENTIALS

from google.cloud import aiplatform

PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION = os.getenv("LOCATION_FOR_CLAUDE", "us-east5")  # Claude models need this

if not PROJECT_ID:
    raise ValueError("PROJECT_ID environment variable is required.")

# Initialize Vertex AI
aiplatform.init(project=PROJECT_ID, location=LOCATION)

def generate_text(prompt, model_name="publishers/anthropic/models/claude-opus-4-1"):
    """
    Generate text using Claude via Vertex AI.
    """
    print(f"\n--- Vertex AI Output (using {model_name}) ---\n")
    try:
        from vertexai.generative_models import GenerativeModel
        model = GenerativeModel(model_name)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error using model {model_name}: {str(e)}"

if __name__ == "__main__":
    prompt = "Explain quantum computing to a 10-year-old."
    result = generate_text(prompt)
    print(result)
