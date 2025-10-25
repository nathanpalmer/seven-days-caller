#!/usr/bin/env python3
"""
Flask server to serve TwiML and audio file for Twilio calls.
This server needs to be publicly accessible (use ngrok or deploy to a server).
"""

from flask import Flask, send_file, Response
import os

app = Flask(__name__)

# Get the directory where this script is located
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
AUDIO_FILE = os.path.join(BASE_DIR, 'seven-days-audio.mp3')

@app.route('/audio')
def serve_audio():
    """Serve the MP3 audio file."""
    return send_file(AUDIO_FILE, mimetype='audio/mpeg')

@app.route('/twiml')
def twiml():
    """
    Generate TwiML to play the audio when call is answered.
    TwiML is Twilio's XML-based instruction language.
    """
    # Get the full URL for the audio file
    # Try PUBLIC_URL env var first, otherwise build from request
    from flask import request

    public_url = os.environ.get('PUBLIC_URL')
    if not public_url:
        # Build URL from the request
        scheme = request.headers.get('X-Forwarded-Proto', request.scheme)
        host = request.headers.get('X-Forwarded-Host', request.host)
        public_url = f"{scheme}://{host}"

    audio_url = f"{public_url}/audio"

    twiml_response = f"""<?xml version="1.0" encoding="UTF-8"?>
<Response>
    <Play>{audio_url}</Play>
    <Pause length="1"/>
    <Hangup/>
</Response>"""

    return Response(twiml_response, mimetype='application/xml')

@app.route('/')
def index():
    """Simple index page to verify server is running."""
    return """
    <h1>Seven Days Audio Server</h1>
    <p>Server is running!</p>
    <ul>
        <li><a href="/audio">Audio File</a></li>
        <li><a href="/twiml">TwiML Response</a></li>
    </ul>
    """

if __name__ == '__main__':
    # Run on all interfaces so it can be accessed externally
    # Use PORT from environment (for Fly.io) or default to 5000
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
