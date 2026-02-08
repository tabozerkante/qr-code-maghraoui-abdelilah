from flask import Flask, request, send_file
import qrcode

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        text = request.form["text"]
        img = qrcode.make(text)
        img.save("qrcode.png")
        return send_file("qrcode.png", mimetype="image/png")

    return """
    <!DOCTYPE html>
    <html lang="ar">
    <head>
        <meta charset="UTF-8">
        <title>مولد QR Code</title>
    </head>
    <body style="text-align:center;font-family:Arial">
        <h1>مولد QR Code باستخدام Python</h1>
        <form method="post">
            <input type="text" name="text" placeholder="أدخل نصًا أو رابطًا" required>
            <br><br>
            <button type="submit">إنشاء QR</button>
        </form>
    </body>
    </html>
    """

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)