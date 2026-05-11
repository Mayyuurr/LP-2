import time

def tech_store_chatbot():
    # Knowledge base: Keyword -> Response
    responses = {
        "hours": "We are open Monday to Friday, 9:00 AM to 8:00 PM, and weekends 10:00 AM to 6:00 PM.",
        "location": "Our flagship store is located at 123 Digital Ave, Tech City.",
        "price": "For pricing, please visit our website's catalog or provide a specific product name.",
        "return": "You can return items within 30 days of purchase with a valid receipt.",
        "delivery": "We offer standard shipping (3-5 days) and express shipping (next day).",
        "help": "I can help you with store hours, location, pricing, returns, and delivery info."
    }

    print("Chatbot: Hello! I'm the TechStore Assistant. How can I help you today?")
    print("(Type 'quit' or 'exit' to end the chat)")

    while True:
        # Get user input
        user_input = input("You: ").lower()

        # Exit condition
        if user_input in ["quit", "exit", "bye"]:
            print("Chatbot: Thank you for visiting TechStore. Have a great day!")
            break
        
        # Processing time simulation
        time.sleep(0.5)

        # Logic to find the best match
        found_match = False
        for keyword in responses:
            if keyword in user_input:
                print(f"Chatbot: {responses[keyword]}")
                found_match = True
                break
        
        # Fallback if no keyword is found
        if not found_match:
            print("Chatbot: I'm sorry, I didn't quite catch that. Could you try asking about our 'hours', 'returns', or 'location'?")

# Run the chatbot
if __name__ == "__main__":
    tech_store_chatbot()