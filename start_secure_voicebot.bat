@echo off
echo Starting Secure Voice Bot...
echo.
echo 🔒 HTTPS Server will start on https://localhost:5000
echo ✅ Microphone access will work securely!
echo ⚠️  Accept the security warning - it's safe (self-signed certificate)
echo.
echo Press Ctrl+C to stop the server
echo.
python voicebot_secure.py
pause
