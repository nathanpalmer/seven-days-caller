#!/usr/bin/env python3
"""
Twilio caller script that calls a number and plays audio every 15 minutes.
"""

import os
import time
from datetime import datetime
from twilio.rest import Client

# Twilio credentials - set these as environment variables
TWILIO_ACCOUNT_SID = os.environ.get('TWILIO_ACCOUNT_SID')
TWILIO_AUTH_TOKEN = os.environ.get('TWILIO_AUTH_TOKEN')
TWILIO_PHONE_NUMBER = os.environ.get('TWILIO_PHONE_NUMBER')  # Your Twilio number

# Target phone number
TO_NUMBER = os.environ.get('PHONE_NUMBER', '+16505555555')  # Your number

# Public URL where your audio_server.py is accessible
# You MUST replace this with your actual public URL (e.g., ngrok URL or deployed server)
PUBLIC_URL = os.environ.get('PUBLIC_URL', 'http://your-public-url-here.com')

# Call interval in seconds (15 minutes = 900 seconds)
CALL_INTERVAL = 15 * 60


def make_call():
    """Make a call using Twilio API."""
    try:
        # Initialize Twilio client
        client = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

        # Create the call
        call = client.calls.create(
            to=TO_NUMBER,
            from_=TWILIO_PHONE_NUMBER,
            url=f'{PUBLIC_URL}/twiml',  # TwiML endpoint that will play the audio
            method='GET'
        )

        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f"[{timestamp}] Call initiated: SID={call.sid}, Status={call.status}")
        return True

    except Exception as e:
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        print(f"[{timestamp}] Error making call: {e}")
        return False


def validate_config():
    """Validate that all required configuration is set."""
    errors = []

    if not TWILIO_ACCOUNT_SID:
        errors.append("TWILIO_ACCOUNT_SID environment variable not set")
    if not TWILIO_AUTH_TOKEN:
        errors.append("TWILIO_AUTH_TOKEN environment variable not set")
    if not TWILIO_PHONE_NUMBER:
        errors.append("TWILIO_PHONE_NUMBER environment variable not set")
    if PUBLIC_URL == 'http://your-public-url-here.com':
        errors.append("PUBLIC_URL needs to be set to your actual public server URL")

    if errors:
        print("Configuration errors:")
        for error in errors:
            print(f"  - {error}")
        return False

    return True


def main():
    """Main loop that makes calls every 15 minutes."""
    print("Seven Days Caller Script")
    print("=" * 50)
    print(f"Target number: {TO_NUMBER}")
    print(f"Call interval: {CALL_INTERVAL} seconds ({CALL_INTERVAL // 60} minutes)")
    print(f"TwiML URL: {PUBLIC_URL}/twiml")
    print("=" * 50)

    # Validate configuration
    if not validate_config():
        print("\nPlease fix the configuration errors and try again.")
        return

    print("\nStarting call loop... Press Ctrl+C to stop.\n")

    call_count = 0
    try:
        while True:
            call_count += 1
            print(f"\n--- Call #{call_count} ---")

            success = make_call()

            if success:
                print(f"Waiting {CALL_INTERVAL} seconds until next call...")
                time.sleep(CALL_INTERVAL)
            else:
                print("Waiting 60 seconds before retrying due to error...")
                time.sleep(60)

    except KeyboardInterrupt:
        print("\n\nStopping caller script...")
        print(f"Total calls made: {call_count}")


if __name__ == '__main__':
    main()
