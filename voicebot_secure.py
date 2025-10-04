from flask import Flask, render_template, request, jsonify
import os
from dotenv import load_dotenv
import json
import ssl

# Load environment variables
load_dotenv()

app = Flask(__name__)

# OpenAI configuration (optional)
try:
    import openai
    openai.api_key = os.getenv('OPENAI_API_KEY')
    OPENAI_AVAILABLE = True
except ImportError:
    OPENAI_AVAILABLE = False
    print("OpenAI not available - using fallback responses")

# Personal responses data - customize these with your actual responses
PERSONAL_RESPONSES = {
    "life_story": "I'm a passionate AI engineer who started my journey in computer science with a deep fascination for machine learning. Over the years, I've worked on various projects ranging from natural language processing to computer vision, always driven by the desire to create technology that makes a real difference in people's lives.",
    
    "superpower": "My #1 superpower is my ability to break down complex technical problems into manageable, understandable pieces. I can take a challenging AI problem and explain it in simple terms while also implementing elegant solutions that are both efficient and maintainable.",
    
    "growth_areas": "The top 3 areas I'd like to grow in are: 1) Advanced AI agent architectures and multi-modal systems, 2) Leadership and team management in technical environments, and 3) Product strategy and understanding user needs at a deeper level to build more impactful AI solutions.",
    
    "misconception": "A common misconception my coworkers have about me is that I'm always serious and focused only on work. While I am dedicated to my projects, I actually have a great sense of humor and love collaborating with others. I believe that a positive, fun work environment leads to better innovation and team cohesion.",
    
    "boundaries": "I push my boundaries by constantly taking on projects that are slightly outside my comfort zone. Whether it's learning a new AI framework, diving into unfamiliar domains, or taking on leadership roles, I believe growth happens at the edge of what you know. I also seek feedback actively and use it to improve both technically and personally."
}

def get_personal_response(question):
    """Generate a personalized response using OpenAI API or fallback responses"""
    try:
        # Check if OpenAI is available and we have a valid API key
        api_key = os.getenv('OPENAI_API_KEY')
        if not OPENAI_AVAILABLE or not api_key or api_key == 'sk-test-key-replace-with-real-key':
            # Use fallback responses for demo
            return get_fallback_response(question)
        
        # Create a prompt that makes the AI respond as the user
        prompt = f"""
        You are responding to interview questions about yourself. Here's some context about you:
        
        Life Story: {PERSONAL_RESPONSES['life_story']}
        Superpower: {PERSONAL_RESPONSES['superpower']}
        Growth Areas: {PERSONAL_RESPONSES['growth_areas']}
        Misconception: {PERSONAL_RESPONSES['misconception']}
        Pushing Boundaries: {PERSONAL_RESPONSES['boundaries']}
        
        Question: {question}
        
        Respond naturally as if you're answering this question about yourself in a conversational interview setting. Keep it personal, authentic, and engaging. Limit your response to 2-3 sentences.
        """
        
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a friendly, professional person answering interview questions about yourself. Be authentic and conversational."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=150,
            temperature=0.7
        )
        
        return response.choices[0].message.content.strip()
    
    except Exception as e:
        print(f"OpenAI error: {e}")
        return get_fallback_response(question)

def get_fallback_response(question):
    """Fallback responses when OpenAI API is not available"""
    question_lower = question.lower()
    
    if "life story" in question_lower or "story" in question_lower:
        return PERSONAL_RESPONSES['life_story']
    elif "superpower" in question_lower or "strength" in question_lower:
        return PERSONAL_RESPONSES['superpower']
    elif "grow" in question_lower or "improve" in question_lower or "develop" in question_lower:
        return PERSONAL_RESPONSES['growth_areas']
    elif "misconception" in question_lower or "think" in question_lower or "perceive" in question_lower:
        return PERSONAL_RESPONSES['misconception']
    elif "boundaries" in question_lower or "limits" in question_lower or "challenge" in question_lower:
        return PERSONAL_RESPONSES['boundaries']
    else:
        return "That's a great question! I'd love to share more about myself. Could you ask me something more specific about my background, strengths, or goals?"

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask_question():
    try:
        data = request.get_json()
        question = data.get('question', '').strip()
        
        if not question:
            return jsonify({'error': 'Please provide a question'}), 400
        
        # Get AI response
        response = get_personal_response(question)
        
        return jsonify({
            'question': question,
            'response': response,
            'success': True
        })
    
    except Exception as e:
        return jsonify({'error': 'Something went wrong. Please try again.'}), 500

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

if __name__ == '__main__':
    # Create a simple SSL context for HTTPS
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    
    # Generate self-signed certificate
    try:
        from cryptography import x509
        from cryptography.x509.oid import NameOID
        from cryptography.hazmat.primitives import hashes
        from cryptography.hazmat.primitives.asymmetric import rsa
        from cryptography.hazmat.primitives import serialization
        import datetime
        
        # Generate private key
        private_key = rsa.generate_private_key(
            public_exponent=65537,
            key_size=2048,
        )
        
        # Create certificate
        subject = issuer = x509.Name([
            x509.NameAttribute(NameOID.COUNTRY_NAME, "US"),
            x509.NameAttribute(NameOID.STATE_OR_PROVINCE_NAME, "CA"),
            x509.NameAttribute(NameOID.LOCALITY_NAME, "San Francisco"),
            x509.NameAttribute(NameOID.ORGANIZATION_NAME, "VoiceBot"),
            x509.NameAttribute(NameOID.COMMON_NAME, "localhost"),
        ])
        
        cert = x509.CertificateBuilder().subject_name(
            subject
        ).issuer_name(
            issuer
        ).public_key(
            private_key.public_key()
        ).serial_number(
            x509.random_serial_number()
        ).not_valid_before(
            datetime.datetime.utcnow()
        ).not_valid_after(
            datetime.datetime.utcnow() + datetime.timedelta(days=365)
        ).add_extension(
            x509.SubjectAlternativeName([
                x509.DNSName("localhost"),
            ]),
            critical=False,
        ).sign(private_key, hashes.SHA256())
        
        # Write files
        with open("cert.pem", "wb") as f:
            f.write(cert.public_bytes(serialization.Encoding.PEM))
        
        with open("key.pem", "wb") as f:
            f.write(private_key.private_bytes(
                encoding=serialization.Encoding.PEM,
                format=serialization.PrivateFormat.PKCS8,
                encryption_algorithm=serialization.NoEncryption()
            ))
        
        # Load the certificate
        context.load_cert_chain('cert.pem', 'key.pem')
        
        print("🔒 Starting SECURE HTTPS server on https://localhost:5000")
        print("✅ Microphone access will work securely!")
        print("⚠️  Accept the security warning - it's safe (self-signed certificate)")
        
        app.run(debug=True, host='0.0.0.0', port=5000, ssl_context=context)
        
    except Exception as e:
        print(f"SSL setup failed: {e}")
        print("🔄 Falling back to HTTP server")
        print("💡 For microphone access, use Chrome flag method:")
        print("   chrome://flags/#unsafely-treat-insecure-origin-as-secure")
        print("   Add: http://localhost:5000")
        app.run(debug=True, host='0.0.0.0', port=5000)
