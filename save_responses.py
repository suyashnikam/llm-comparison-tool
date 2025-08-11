import os
from datetime import datetime

def save_response_to_markdown(response_text, model_name, prompt, filename="llm_responses.md"):
    """Save response to markdown file"""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    markdown_content = f"""
## {model_name} Response
**Timestamp:** {timestamp}  
**Prompt:** {prompt}

{response_text}

---
"""
    
    # Append to file
    with open(filename, 'a', encoding='utf-8') as f:
        f.write(markdown_content)
    
    print(f"Response saved to {filename}")

def main():
    print("=== Response Saver ===")
    print("This script helps you save responses from your terminal to a markdown file.")
    print("After running gemini.py or claude.py, copy the response and paste it here.")
    print()
    
    model_name = input("Enter model name (e.g., gemini-1.5-flash, claude-opus-4-1): ")
    prompt = input("Enter the prompt that was used: ")
    
    print("\nPaste the response from your terminal (press Ctrl+D when done):")
    response_lines = []
    try:
        while True:
            line = input()
            response_lines.append(line)
    except EOFError:
        pass
    
    response_text = '\n'.join(response_lines)
    
    if response_text.strip():
        save_response_to_markdown(response_text, model_name, prompt)
        print("Response saved successfully!")
    else:
        print("No response text provided.")

if __name__ == "__main__":
    main() 