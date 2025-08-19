from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

@app.route("/whatsapp", methods=['POST'])
def whatsapp_reply():
    incoming_msg = request.values.get('Body', '').lower()
    resp = MessagingResponse()
    msg = resp.message()
    
    if 'merhaba' in incoming_msg:
        msg.body("Merhaba 👋, nasıl yardımcı olabilirim?")
    elif 'sipariş' in incoming_msg:
        msg.body("Sipariş vermek için ürün adını yazabilirsiniz.")
    else:
        msg.body("Anlayamadım, lütfen tekrar deneyin 😊")

    return str(resp)

if __name__ == "__main__":
    app.run(port=5000, debug=True)
