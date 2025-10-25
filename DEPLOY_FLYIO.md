# Deploy to Fly.io

Quick guide to deploy the Seven Days audio server to Fly.io.

## Prerequisites

1. Install the Fly CLI:
   ```bash
   brew install flyctl
   ```

2. Login to your Fly.io account:
   ```bash
   fly auth login
   ```

## Deployment Steps

### 1. Create and Deploy the App

```bash
# Launch the app (this will create and deploy)
fly launch --no-deploy

# When prompted:
# - App name: seven-days-caller (or choose your own)
# - Region: Choose closest to you (e.g., sjc for San Jose)
# - Don't add databases
# - Deploy now? No (we'll deploy manually after)
```

### 2. Set the Port Environment Variable

```bash
fly secrets set PORT=8080
```

### 3. Deploy the Application

```bash
fly deploy
```

### 4. Get Your App URL

```bash
fly status
```

Look for the hostname (e.g., `seven-days-caller.fly.dev`)

Your app will be available at: `https://seven-days-caller.fly.dev`

### 5. Test the Deployment

```bash
# Test the TwiML endpoint
curl https://seven-days-caller.fly.dev/twiml

# Test the audio endpoint
curl -I https://seven-days-caller.fly.dev/audio
```

### 6. Update caller.py with Your Fly.io URL

```bash
export PUBLIC_URL='https://seven-days-caller.fly.dev'
```

Then run the caller:
```bash
python caller.py
```

## Useful Fly.io Commands

```bash
# View logs
fly logs

# Check app status
fly status

# Open app in browser
fly open

# SSH into the container
fly ssh console

# Scale down (stop the app)
fly scale count 0

# Scale up (start the app)
fly scale count 1

# Destroy the app
fly apps destroy seven-days-caller
```

## Troubleshooting

**App won't start:**
```bash
fly logs
```

**Check if audio file is included:**
```bash
fly ssh console
ls -lh seven-days-audio.mp3
```

**Update the app after changes:**
```bash
fly deploy
```

## Cost

Fly.io free tier includes:
- Up to 3 shared-cpu-1x 256mb VMs
- 160GB outbound data transfer

This should be well within free tier limits for your use case!
