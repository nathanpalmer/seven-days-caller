# Seven Days Auto Caller

Automatically calls a phone number every 15 minutes and plays an audio file using Twilio.

## Setup Instructions

### 1. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Twilio Account

1. Go to [Twilio](https://www.twilio.com) and sign up for an account
2. Get a Twilio phone number (can use trial account)
3. Find your Account SID and Auth Token in the Twilio Console
4. **Important**: Verify your phone number (650-442-0071) in the Twilio Console:
   - Go to Phone Numbers → Verified Caller IDs
   - Click "Add a new number"
   - Enter your number and complete verification
   - This allows you to call your own number even on a trial account

### 3. Set Up Public Server (Required for Twilio)

Twilio needs to access your TwiML and audio file via a public URL. You have two options:

#### Option A: Use ngrok (Quick & Easy for Testing)

1. Install [ngrok](https://ngrok.com/download)
2. Run ngrok to expose your local server:
   ```bash
   ngrok http 5000
   ```
3. Copy the public HTTPS URL (e.g., `https://abc123.ngrok.io`)
4. Use this URL as your PUBLIC_URL environment variable

#### Option B: Deploy to a Server

Deploy `audio_server.py` and `seven-days-audio.mp3` to a cloud server (AWS, Heroku, DigitalOcean, etc.) and use that URL.

### 4. Configure Environment Variables

Set the following environment variables:

```bash
export TWILIO_ACCOUNT_SID='your_account_sid'
export TWILIO_AUTH_TOKEN='your_auth_token'
export TWILIO_PHONE_NUMBER='your_twilio_number'  # Format: +1234567890
export PUBLIC_URL='your_public_url'  # From ngrok or your server
```

### 5. Run the Scripts

**Terminal 1 - Start the audio server:**
```bash
python audio_server.py
```

**Terminal 2 - Start the caller (in a separate terminal):**
```bash
python caller.py
```

## How It Works

1. **audio_server.py**: Flask web server that:
   - Serves the MP3 audio file at `/audio`
   - Provides TwiML instructions at `/twiml` to play the audio
   - Must be publicly accessible for Twilio to fetch

2. **caller.py**: Makes calls every 15 minutes using Twilio API:
   - Calls your number (650-442-0071)
   - When answered, Twilio fetches TwiML from your server
   - TwiML instructs Twilio to play the audio file
   - Waits 15 minutes and repeats

## Testing

1. Make sure both scripts are running
2. Check the audio server is accessible: visit `http://localhost:5000` locally
3. Check ngrok/public URL is working: visit `https://your-public-url.com`
4. The caller script will make the first call immediately
5. You should receive a call and hear the audio

## Stopping the Scripts

Press `Ctrl+C` in each terminal to stop the scripts.

## Troubleshooting

- **"Unverified number" error**: Make sure you verified 650-442-0071 in Twilio Console
- **Twilio can't reach URL**: Ensure ngrok is running and PUBLIC_URL is set correctly
- **No audio plays**: Check that `seven-days-audio.mp3` exists and audio server is running
- **Call fails immediately**: Check your Twilio account balance and credentials

## Notes

- With a trial account, you must verify any numbers you call
- Calls will incur charges based on Twilio's pricing
- Each call costs approximately $0.013-0.02 depending on your plan
- 15 minute intervals = 96 calls/day = ~$1.25-1.90/day
