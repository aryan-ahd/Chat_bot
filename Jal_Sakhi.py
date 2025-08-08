#install google-generativeai python-dotenv before run this code
import random
import os
import google.generativeai as genai

Api_Key = "AIzaSyDUtloBT-CtWdt8JAcVX8KGG9XGh1khXto"

genai.configure(api_key=Api_Key)

waterTips = [
    "Fix leaky taps to save up to 10,000 liters per year.",
    "Use a bucket instead of a hose when washing your car.",
    "Collect rainwater for gardening and cleaning.",
    "Turn off the tap while brushing your teeth.",
    "Run washing machines only when full.",
    "Use low-flow showerheads to conserve water.",
]

promt = """
You are Jal Sakhi, a kind and helpful assistant who teaches people about water conservation and sanitation.
Always use simple, friendly language. Encourage water-saving habits.
"""

model = genai.GenerativeModel("models/gemini-1.5-flash-latest")

def gettingReply(user_message, context=""):
    prompt = f"{promt}\n{context}\nUser: {user_message}\nJal Sakhi:"
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Error: {str(e)}"
def chat():
    print("=" * 60)
    print("Welcome to Jal Sakhi – Your Water Conservation Assistant")
    print("Type 'tip' for a random water-saving tip.")
    print("Type 'exit' to quit.")
    print("=" * 60)

    context = ""
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            print("Jal Sakhi: Thank you! Keep saving water")
            break
        elif user_input.lower() == "tip":
            print(f"Jal Sakhi: {random.choice(waterTips)}")
        else:
            reply = gettingReply(user_input, context)
            print(f"Jal Sakhi: {reply}")
            context += f"\nUser: {user_input}\nJal Sakhi: {reply}"

chat()