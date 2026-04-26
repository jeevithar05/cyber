from flask import Flask, request, jsonify, render_template
import openai

app = Flask(__name__)

# Replace with your actual API key when you have one
openai.api_key = "YOUR_OPENAI_API_KEY" 

@app.route("/")
def home():
    # This serves your website to the browser
    return render_template("index.html")

@app.route("/analyze", methods=["POST"])
def analyze():
    # This receives the text from your website in real-time
    data = request.json
    user_input = data.get("input")
    
    prompt = f"""
    You are a Senior Cybersecurity Analyst. Analyze the following for phishing or scams:
    '{user_input}'
    
    Return EXACTLY this format:
    Risk Level: [Safe/Suspicious/Malicious]
    Threat Score: [0-100]
    Explanation: [1 simple sentence]
    """
    
    try:
        # Mock response for testing without an API key right now
        result = "Risk Level: Malicious\nThreat Score: 95\nExplanation: This is a classic urgency-based phishing scam to steal data."
        
        return jsonify({"success": True, "result": result})
    except Exception as e:
        return jsonify({"success": False, "result": str(e)})

if __name__ == "__main__":
    app.run(debug=True)
    
