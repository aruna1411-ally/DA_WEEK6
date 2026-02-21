from PIL import Image, ImageDraw, ImageFont
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
GIF_PATH = os.path.join(BASE_DIR, "dashboard_demo.gif")

frames = []

texts = [
    "Interactive Sales Dashboard",
    "Sales Distribution Analysis",
    "Regional Performance",
    "Correlation Insights",
    "Trend Analysis",
    "Interactive Visualization"
]

for text in texts:
    img = Image.new("RGB", (800, 500), "white")
    draw = ImageDraw.Draw(img)

    draw.rectangle([20,20,780,480], outline="black", width=3)
    draw.text((200, 220), text, fill="black")

    frames.append(img)

frames[0].save(
    GIF_PATH,
    save_all=True,
    append_images=frames[1:],
    duration=800,
    loop=0
)

print("dashboard_demo.gif created successfully!")
