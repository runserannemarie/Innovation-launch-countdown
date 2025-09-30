
# Simple Countdown PNG Service (Text Only)

This service generates a PNG countdown (white background, Verdana dark-blue text)
to **08 Oct 2025, 10:00 Europe/Zurich**.

## Run locally
```bash
pip install -r requirements.txt
python app.py
# open http://localhost:8000/countdown.png
```

## Deploy (Render / Railway)
- Start command: `gunicorn app:app`
- Open `/countdown.png` for the image

## Outlook Signature Integration
```html
<img src="https://YOUR-SERVICE.onrender.com/countdown.png"
     alt="Countdown" width="520" height="120"
     style="border:0;display:block;">
```
