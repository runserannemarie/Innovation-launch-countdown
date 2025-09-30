from datetime import datetime
from zoneinfo import ZoneInfo
from flask import Flask, Response
from PIL import Image, ImageDraw, ImageFont
import io, os

TITLE      = "Innovation launch"
TARGET     = datetime(2025, 10, 8, 10, 0, 0, tzinfo=ZoneInfo("Europe/Zurich"))
BG_COLOR   = "#ffffff"   # fond blanc
FG_COLOR   = "#0f1724"   # texte bleu nuit
WIDTH      = 520
HEIGHT     = 120

app = Flask(__name__)

def load_font(size=28):
    for name in ["Verdana.ttf", "verdana.ttf", "DejaVuSans.ttf"]:
        try:
            return ImageFont.truetype(name, size=size)
        except:
            continue
    return ImageFont.load_default()

@app.route("/countdown.png")
def countdown_png():
    now = datetime.now(ZoneInfo("Europe/Zurich"))
    diff = TARGET - now
    if diff.total_seconds() <= 0:
        status = "Live now 🎉"
    else:
        days = max(0, diff.days)
        rem = max(0, diff.seconds)
        hours = rem // 3600
        minutes = (rem % 3600) // 60
        seconds = rem % 60
        status = f"{days:02d}d : {hours:02d}h : {minutes:02d}m : {seconds:02d}s"

    img = Image.new("RGB", (WIDTH, HEIGHT), BG_COLOR)
    draw = ImageDraw.Draw(img)
    font = load_font(28)

    tw = draw.textlength(status, font=font)
    draw.text(((WIDTH - tw) / 2, (HEIGHT - font.size) / 2),
              status, font=font, fill=FG_COLOR)

    buf = io.BytesIO()
    img.save(buf, "PNG")
    buf.seek(0)
    return Response(buf.read(), mimetype="image/png")

@app.route("/")
def root():
    return "Countdown → /countdown.png"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
