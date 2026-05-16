import speech_recognition as sr
from reportlab.pdfgen import canvas

r = sr.Recognizer()
items = []

def listen():
    with sr.Microphone() as source:
        print("🎙️ Speak (say 'exit' to finish)")
        r.adjust_for_ambient_noise(source)
        audio = r.listen(source, timeout=5)

    try:
        return r.recognize_google(audio).strip()
    except:
        return ""

# Voice Input Loop
while True:
    text = listen()

    if not text:
        continue

    print("You said:", text)

    if text.lower() == "exit":
        break

    words = text.split()
    price = ""

    # Find price
    for w in words:
        if w.replace(".", "", 1).isdigit():
            price = w
            break

    # Find item name
    item_name = " ".join(
        w for w in words
        if not w.replace(".", "", 1).isdigit()
        and w.lower() != "rs"
    ).capitalize()

    if price:
        items.append((item_name, price))
        print(f"Added: {item_name}    Rs {price}")
    else:
        print("Please repeat and say item with price")

# Generate PDF Report
c = canvas.Canvas("Items_Report.pdf")

c.setFont("Helvetica-Bold", 16)
c.drawString(200, 800, "Item Report")

c.setFont("Helvetica", 12)

y = 770

for i, (name, price) in enumerate(items, 1):
    c.drawString(50, y, f"{i}. {name} -------- Rs {price}")
    y -= 20

c.save()

print("✅ Report PDF Saved: Items_Report.pdf")