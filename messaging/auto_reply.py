
def generate_response(message):
    message = message.lower()
    if "available" in message or "call" in message:
        return "I am currently in focus mode. Can we scheduled a time later today?"
    return "I've received your message and will get back to you shortly."