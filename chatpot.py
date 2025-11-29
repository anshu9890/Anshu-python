import google.generativeai as genai

# Your API Key
key = "Enter your api key"
genai.configure(api_key=key)

# Load the AI model
model = genai.GenerativeModel("gemini-2.5-flash")

print("----- Welcome to Student AI Chatbot -----")
print("Type anything to chat.")
print("Type 'exit' to close the chatbot.")
print("------------------------------------------")

while True:
    user = input("You: ")

    # Exit condition
    if user.lower() == "exit":
        print("Bot: Bye! Have a nice day 😊")
        break

    # Generate response from AI
    response = model.generate_content(user)

    # Print AI reply
    print("Bot:", response.text)
