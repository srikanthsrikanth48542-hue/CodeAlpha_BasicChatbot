# CodeAlpha Task 4 - Basic Chatbot
# Student Name: UPPALA SRIKANTH
# Student ID: CA/DF1/489657

def get_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hi! How can I help you today?"
    elif "how are you" in user_input:
        return "I'm doing great, thanks for asking! How about you?"
    elif "your name" in user_input:
        return "I'm CodeBot, your friendly chatbot built by Srikanth."
    elif "python" in user_input:
        return "Python is a very popular programming language for AI and Web Development."
    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a great day!"
    else:
        return "Sorry, I didn't understand. Can you ask something else?"

print("=== CodeAlpha Basic Chatbot ===")
print("Type 'bye' to exit")

while True:
    user = input("You: ")
    reply = get_response(user)
    print("Bot:", reply)

    if "bye" in user.lower() or "exit" in user.lower():
        break