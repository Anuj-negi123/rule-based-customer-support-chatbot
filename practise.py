#  Assignment: Rule-Based Customer Support Chatbot (Python)

#  Step 1: Create responses (Dictionary)

responses = {
    "login": "You can reset your password using 'Forgot Password' on login page.",
    "pricing": "We offer Basic, Pro and Premium plans.",
    "refund": "Our refund policy allows refunds within 7 days.",
    "contact": "You can contact support at support@techsupport.com",
    "fallback": "Sorry, I didn't understand that. Can you rephrase?"
}

# 🔹 2. Keyword Lists (Understanding User Intent)

login_keywords = ["password", "login", "sign in"]
pricing_keywords = ["price", "cost", "plan"]
refund_keywords = ["refund", "money back"]
contact_keywords = ["contact", "email", "support"]
exit_keywords = ["bye", "exit", "quit"]


# Function to process user input

def handle_user_input(user_input):
    user_input = user_input.lower()   # string method

    for word in login_keywords:
        if word in user_input:
            return responses["login"]

    for word in pricing_keywords:
        if word in user_input:
            return responses["pricing"]

    for word in refund_keywords:
        if word in user_input:
            return responses["refund"]

    for word in contact_keywords:
        if word in user_input:
            return responses["contact"]

    for word in exit_keywords:
        if word in user_input:
            return "exit"

    return responses["fallback"]


# Main chatbot program

print("Bot: Hello! Welcome to TechSupport Bot ")
print("Bot: How can I help you today?")

while True:
    user_message = input("User: ")

    bot_response = handle_user_input(user_message)

    if bot_response == "exit":
        print("Bot: Thanks for chatting! Have a great day 😊")
        break
    else:
        print("Bot:", bot_response)


