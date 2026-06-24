from flask import Flask, render_template, render_template_string, request
from jinja2 import TemplateNotFound

app = Flask(__name__)

def encrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base + shift) % 26 + base)
        else:
            result += char
    return result

def decrypt(text, shift):
    result = ""
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result += chr((ord(char) - base - shift) % 26 + base)
        else:
            result += char
    return result

@app.route("/", methods=["GET", "POST"])
def home():
    encrypted = ""
    decrypted = ""
    message = ""
    shift_value = "0"

    if request.method == "POST":
        message = request.form.get("message", "")
        shift_value = request.form.get("shift", "0")

        try:
            shift = int(shift_value)
        except ValueError:
            shift = 0

        encrypted = encrypt(message, shift)
        decrypted = decrypt(encrypted, shift)

    html = """
    <!doctype html>
    <html>
      <head>
        <meta charset="utf-8">
        <title>Caesar Cipher</title>
        <style>
          body {
            margin: 0;
            padding: 0;
            min-height: 100vh;
            font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
            color: #e8f1ff;
            background: radial-gradient(circle at top, #0b1a36 0%, #02111f 45%, #040812 100%);
            background-attachment: fixed;
          }
          body::before {
            content: "";
            position: fixed;
            inset: 0;
            background-image: radial-gradient(circle at 20% 20%, rgba(0,255,255,0.12), transparent 20%),
                              radial-gradient(circle at 80% 10%, rgba(58, 196, 255, 0.08), transparent 16%),
                              linear-gradient(135deg, rgba(255,255,255,0.02) 0%, transparent 25%);
            pointer-events: none;
            z-index: 0;
          }
          .container {
            position: relative;
            z-index: 1;
            max-width: 760px;
            margin: 40px auto;
            padding: 30px 30px 40px;
            background: rgba(8, 18, 38, 0.88);
            border: 1px solid rgba(82, 172, 255, 0.14);
            border-radius: 18px;
            box-shadow: 0 24px 80px rgba(0, 0, 0, 0.35);
          }
          h1 {
            margin: 0 0 24px;
            text-align: center;
            letter-spacing: 1px;
            font-size: 2rem;
          }
          form {
            display: grid;
            gap: 18px;
          }
          label {
            display: block;
            font-size: 0.95rem;
            line-height: 1.5;
          }
          textarea,
          input[type="number"] {
            width: 100%;
            border-radius: 10px;
            border: 1px solid rgba(255,255,255,0.12);
            background: rgba(14, 30, 60, 0.95);
            color: #eef7ff;
            padding: 12px 14px;
            font-size: 1rem;
            transition: border-color 0.2s ease;
          }
          textarea {
            min-height: 120px;
            resize: vertical;
          }
          input[type="number"]:focus,
          textarea:focus {
            outline: none;
            border-color: #65b9ff;
          }
          button {
            width: 160px;
            padding: 12px 18px;
            border: none;
            border-radius: 999px;
            background: linear-gradient(135deg, #2f8bff, #1e61c8);
            color: #fff;
            font-size: 1rem;
            cursor: pointer;
            align-self: start;
            transition: transform 0.2s ease, opacity 0.2s ease;
          }
          button:hover {
            transform: translateY(-1px);
            opacity: 0.95;
          }
          .result {
            margin-top: 20px;
            padding: 20px;
            border-radius: 14px;
            background: rgba(12, 26, 54, 0.88);
            border: 1px solid rgba(101, 185, 255, 0.12);
          }
          .result div {
            margin-bottom: 12px;
            word-wrap: break-word;
          }
          .result strong {
            color: #9cd8ff;
          }
        </style>
      </head>
      <body>
        <div class="container">
          <h1>Caesar Cipher</h1>
          <form method="post">
            <label>Message:<br>
              <textarea name="message" rows="4" cols="50">{{ message }}</textarea>
            </label>
            <label>Shift:<br>
              <input type="number" name="shift" value="{{ shift_value }}">
            </label>
            <button type="submit">Submit</button>
          </form>
          {% if encrypted or decrypted %}
            <div class="result"><strong>Encrypted:</strong> {{ encrypted }}</div>
            <div class="result"><strong>Decrypted:</strong> {{ decrypted }}</div>
          {% endif %}
        </div>
      </body>
    </html>
    """

    try:
        return render_template(
            "index.html",
            encrypted=encrypted,
            decrypted=decrypted,
            message=message,
            shift_value=shift_value
        )
    except TemplateNotFound:
        return render_template_string(
            html,
            encrypted=encrypted,
            decrypted=decrypted,
            message=message,
            shift_value=shift_value
        )

if __name__ == "__main__":
  app.run(debug=True)
