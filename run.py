from core.agent import handle_message, handle_meeting

def main():
    print("--- Personal Presence Agent Active ---")
    
    # Simulate an incoming message
    handle_message("Hello, are you available for a call?")
    
    # Simulate a meeting event
    handle_meeting("Sync-Project-Alpha")
    
    print("--- Tasks Complete ---")

if __name__ == "__main__":
    main()