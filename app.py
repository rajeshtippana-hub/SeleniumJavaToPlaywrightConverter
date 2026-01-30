from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import requests
import json
import os
from tools.prompts import SYSTEM_PROMPT, get_conversion_prompt

app = Flask(__name__)
CORS(app)

OLLAMA_API_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "codellama"

# Ensure directories exist
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "converted_tests")
if not os.path.exists(OUTPUT_DIR):
    os.makedirs(OUTPUT_DIR)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/convert', methods=['POST'])
def convert_code():
    data = request.json
    java_code = data.get('java_code', '')
    
    if not java_code:
        return jsonify({"error": "Java code is required"}), 400

    print("🚀 Starting conversion...")
    
    full_prompt = get_conversion_prompt(java_code)
    
    payload = {
        "model": MODEL_NAME,
        "system": SYSTEM_PROMPT,
        "prompt": full_prompt,
        "stream": False,
        "options": {
            "num_predict": 4096,
            "num_ctx": 16384,
            "temperature": 0.1
        }
    }

    try:
        print(f"⏳ Calling Ollama ({MODEL_NAME})...")
        response = requests.post(OLLAMA_API_URL, json=payload)
        response.raise_for_status()
        
        result = response.json()
        raw_text = result.get("response", "")
        
        # Log the raw response for debugging
        print(f"📦 Raw response length: {len(raw_text)}")

        # Attempt to extract code from markdown blocks if present
        content = raw_text
        if "```typescript" in raw_text:
            content = raw_text.split("```typescript")[1].split("```")[0].strip()
        elif "```ts" in raw_text:
            content = raw_text.split("```ts")[1].split("```")[0].strip()
        elif "```" in raw_text:
            content = raw_text.split("```")[1].split("```")[0].strip()

        # Construct payload for UI
        final_payload = {
            "files": [
                {
                    "path": "converted-test.spec.ts",
                    "content": content,
                    "language": "typescript"
                }
            ],
            "logs": ["Converted using CodeLLAMA raw-output mode for maximum completeness."]
        }
        
        # Save to file
        file_path = os.path.join(OUTPUT_DIR, "converted-test.spec.ts")
        with open(file_path, 'w') as f:
            f.write(content)
        
        return jsonify(final_payload)
            
    except requests.exceptions.ConnectionError:
        return jsonify({"error": "Could not connect to Ollama. Is it running?"}), 503
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5001)
