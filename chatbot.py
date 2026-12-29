import random

def chatbot_response(user_input):
    user_input = user_input.lower()

    if "hello" in user_input or "hi" in user_input:
        return "Hello! Welcome. How can I help you?"

    elif "how are you" in user_input:
        return "I am doing great! Thank you for asking."

    elif "your name" in user_input:
        return "I am a Rule-Based AI Chatbot."

    elif "weather" in user_input:
        return "I cannot check live weather, but I hope it is a lovely day!"

    elif "joke" in user_input:
        jokes = [
            "Why did the computer go to the doctor? Because it had a virus!",
            "Why do programmers prefer dark mode? Because light attracts bugs!"
        ]
        return random.choice(jokes)

    elif "thank you" in user_input or "thanks" in user_input or "thankyou" in user_input:
     return "You are welcome!"

    elif "bye" in user_input or "exit" in user_input:
        return "Goodbye! Have a nice day."
    elif "who created you" in user_input:
        return "I was created using Python programming."

    elif "help" in user_input:
        return "I can greet you, tell jokes, and answer simple questions."

    elif "good morning" in user_input:
        return "Good morning! Have a wonderful day!"

    elif "good night" in user_input:
        return "Good night! Sweet dreams!"

    else:
        return "Sorry, I don't understand. Please try another question."


print("================================")
print("     RULE-BASED AI CHATBOT")

print("================================")
print("Type 'bye' to exit the chatbot.")

while True:
    user = input("\nYou: ")
    response = chatbot_response(user)
    print("Chatbot:", response)

    if "bye" in user.lower() or "exit" in user.lower():
        break