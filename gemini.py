import os
from dotenv import load_dotenv
from datetime import datetime

# Load environment variables from .env if present
load_dotenv()

# Set Google credentials from environment variable if provided
GOOGLE_APPLICATION_CREDENTIALS = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
if GOOGLE_APPLICATION_CREDENTIALS:
    os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = GOOGLE_APPLICATION_CREDENTIALS

from google.cloud import aiplatform

# Required environment variables: PROJECT_ID, LOCATION
PROJECT_ID = os.getenv("PROJECT_ID")
LOCATION = os.getenv("LOCATION", "asia-south1")

if not PROJECT_ID:
    raise ValueError("PROJECT_ID environment variable is required.")

# Initialize Vertex AI
aiplatform.init(project=PROJECT_ID, location=LOCATION)

def generate_text(prompt, model_name="gemini-1.5-flash"):
    try:
        from vertexai.generative_models import GenerativeModel
        model = GenerativeModel(model_name)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error using model {model_name}: {str(e)}"

def save_to_markdown(content, model_name, prompt, filename="llm_responses.md"):
    """Save response to markdown file"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    markdown_content = f"""
## {model_name} Response
**Timestamp:** {timestamp}  
**Prompt:** {prompt}

{content}

---
"""
    
    # Append to file
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(markdown_content)
    
    print(f"Response saved to {filename}")

if __name__ == "__main__":
    prompt = "Explain quantum computing to a 10-year-old."
    model_name = "gemini-1.5-flash"
    print(f"\n--- Vertex AI Output (using {model_name}) ---\n")
    result = generate_text(prompt, model_name)
    print(result)
    
    # Save to markdown file
    save_to_markdown(result, model_name, prompt)