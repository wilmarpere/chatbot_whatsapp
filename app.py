from  flask import Flask, request

from twilio.twiml.messaging_response import MessagingResponse
from logic.bot_logic import handle_message

app =  Flask(__name__)

@app.route("/whatsapp", methods=["POST"])

def whatsapp():
    incoming_msg = request.values.get("Body", "").strip()
    sender = request.values.get("From")
    respuesta =handle_message(incoming_msg, sender)
    twilio_response = MessagingResponse()
    twilio_response.message(respuesta)
    return str(twilio_response)

if __name__ == "__main__":
    app.run(debug=True)
