import os
from dotenv import load_dotenv
from flask import Flask, jsonify, render_template, request
from google import genai
from google.genai import types

load_dotenv()

app = Flask(__name__)
client = genai.Client(api_key=os.environ.get("GEMINI_API_KEY"))

SISTEM_TALIMATI = (
    "Senin adın Golo AI. Yardımsever, samimi, net ve Türkçe konuşan bir"
    " yapay zekâ asistanısın."
)

chat = client.chats.create(
    model="gemini-2.5-flash",
    config=types.GenerateContentConfig(system_instruction=SISTEM_TALIMATI),
)


@app.route("/")
def ana_sayfa():
  return render_template("index.html")


@app.route("/sor", methods=["POST"])
def sor():
  veri = request.get_json(silent=True) or {}
  soru = (veri.get("soru") or "").strip()
  if not soru:
    return jsonify({"cevap": "Lütfen bir mesaj yaz."}), 400
  try:
    cevap = chat.send_message(soru)
    return jsonify({"cevap": cevap.text})
  except Exception as e:
    return jsonify({"cevap": f"Bir hata oluştu: {e}"}), 500


if __name__ == "__main__":
  app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)))