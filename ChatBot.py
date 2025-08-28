import datetime

def chatbot_response(user_input):
    user_input = user_input.lower()  # ignore capital/small letters
    
    if "hello" in user_input or "hi" in user_input:
        return "Hello! How can I help you?"
    elif "how are you" in user_input:
        return "I'm just a bot, but I'm doing great! How about you?"
    elif "name" in user_input:
        return "I am a simple chatbot made by Qasim."
    elif "time" in user_input:
        return f"The current time is {datetime.datetime.now().strftime('%H:%M:%S')}"
    elif "bye" in user_input:
        return "Goodbye! Have a great day."
    else:
        return "Sorry, I don't understand that yet."

print("Chatbot: Hi! Type 'bye' to exit.")
while True:
    user = input("You: ")
    response = chatbot_response(user)
    print("Chatbot:", response)
    if "bye" in user.lower():
        break
