# Voice Bot Interview Assistant

A voice-enabled web application that responds to interview questions about yourself using AI.

## Features

- 🎤 **Voice Input**: Click to speak your questions
- 🤖 **AI Responses**: Powered by OpenAI GPT-3.5-turbo
- 🔊 **Voice Output**: Text-to-speech responses
- 📱 **Responsive Design**: Works on desktop and mobile
- 🎯 **Sample Questions**: Pre-loaded interview questions

## Setup

1. **Install Python 3.8+**

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements_voicebot.txt
```

4. **Set up OpenAI API key:**
   - Get your API key from [OpenAI](https://platform.openai.com/api-keys)
   - Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_api_key_here
   ```

5. **Run the application:**
```bash
python voicebot_app.py
```

6. **Open your browser:**
   - Go to `http://localhost:5000`
   - Click the microphone button and ask questions!

## Customization

Edit the `PERSONAL_RESPONSES` dictionary in `voicebot_app.py` to customize your responses:

```python
PERSONAL_RESPONSES = {
    "life_story": "Your life story here...",
    "superpower": "Your superpower here...",
    "growth_areas": "Your growth areas here...",
    "misconception": "Common misconception here...",
    "boundaries": "How you push boundaries here..."
}
```

## Deployment

### Option 1: Heroku (Recommended)
1. Create a `Procfile`:
```
web: gunicorn voicebot_app:app
```

2. Deploy to Heroku:
```bash
heroku create your-app-name
git add .
git commit -m "Initial commit"
git push heroku main
```

3. Set environment variable:
```bash
heroku config:set OPENAI_API_KEY=your_api_key_here
```

### Option 2: Railway
1. Connect your GitHub repo to Railway
2. Set `OPENAI_API_KEY` in Railway dashboard
3. Deploy automatically

### Option 3: Render
1. Connect your GitHub repo to Render
2. Set `OPENAI_API_KEY` in Render dashboard
3. Deploy automatically

## Sample Questions

The app includes these sample questions:
- What should we know about your life story in a few sentences?
- What's your #1 superpower?
- What are the top 3 areas you'd like to grow in?
- What misconception do your coworkers have about you?
- How do you push your boundaries and limits?

## Browser Compatibility

- **Chrome/Edge**: Full voice support
- **Firefox**: Voice input supported
- **Safari**: Limited voice support
- **Mobile**: Touch-friendly interface

## Troubleshooting

- **No voice input**: Ensure microphone permissions are granted
- **API errors**: Check your OpenAI API key and credits
- **Deployment issues**: Verify all environment variables are set

## Security Note

The OpenAI API key is stored as an environment variable for security. Never commit your `.env` file to version control.
