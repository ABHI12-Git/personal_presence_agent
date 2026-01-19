from memory.memory_manager import load_memory, add_history
from messaging.auto_reply import generate_response

def handle_message(user_input):
    print(f"User sent: {user_input}")
    
    # Generate a response using the messaging module
    reply = generate_response(user_input)
    
    # Save the interaction to memory
    add_history({
        "type": "message", 
        "input": user_input, 
        "reply": reply
    })
    
    print(f"Agent Replied: {reply}")
    return reply

def handle_meeting(meeting_id):
    print(f"Monitoring meeting: {meeting_id}")
    add_history({"type": "meeting", "id": meeting_id, "status": "logged"})
    return f"Meeting {meeting_id} recorded."