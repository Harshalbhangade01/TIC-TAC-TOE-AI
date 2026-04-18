"""
TASK 1: CHATBOT WITH RULE-BASED RESPONSES
CodSoft AI Internship
"""

import re

# --- Knowledge Base ---
responses = {
    "greet": {
        "patterns": [r"\bhello\b", r"\bhi\b", r"\bhey\b", r"\bnamaste\b", r"\bhola\b"],
        "replies": ["Hello! How can I help you today? 😊",
                    "Hi there! What can I do for you?",
                    "Hey! Nice to meet you!"]
    },
    "goodbye": {
        "patterns": [r"\bbye\b", r"\bgoodbye\b", r"\bsee you\b", r"\btatata\b", r"\balvida\b"],
        "replies": ["Goodbye! Have a great day! 👋",
                    "See you later! Take care!",
                    "Bye! Come back anytime!"]
    },
    "thanks": {
        "patterns": [r"\bthank(s| you)\b", r"\bshukriya\b", r"\bdhanyawad\b"],
        "replies": ["You're welcome! 😊", "Happy to help!", "Anytime! 🙌"]
    },
    "name": {
        "patterns": [r"\bwhat.*(your name|you called)\b", r"\bwho are you\b", r"\btumhara naam\b"],
        "replies": ["I'm CodBot, your AI assistant made for the CodSoft internship! 🤖",
                    "My name is CodBot! Built with Python ❤️"]
    },
    "age": {
        "patterns": [r"\bhow old\b", r"\bwhat.*age\b", r"\btumhari umar\b"],
        "replies": ["I'm ageless — I run on Python! 🐍", "Age? I was born when this script was run! 😄"]
    },
    "weather": {
        "patterns": [r"\bweather\b", r"\bmausam\b", r"\brain\b", r"\btemperature\b"],
        "replies": ["I can't check live weather, but I hope it's sunny wherever you are! ☀️",
                    "Try weather.com for live updates! I'm just a chatbot 🌦️"]
    },
    "joke": {
        "patterns": [r"\bjoke\b", r"\bfunny\b", r"\blaugh\b", r"\bmaza\b"],
        "replies": [
            "Why do programmers prefer dark mode? Because light attracts bugs! 🐛😂",
            "I told my computer I needed a break. Now it won't stop sending me Kit-Kat ads 🍫",
            "Why did the AI go to school? To improve its neural network! 📚"
        ]
    },
    "help": {
        "patterns": [r"\bhelp\b", r"\bsupport\b", r"\bwhat can you do\b", r"\bkya kar sakte\b"],
        "replies": [
            "I can chat with you, tell jokes, answer basic questions, and keep you company! Try:\n"
            "  - 'Tell me a joke'\n  - 'What is AI?'\n  - 'Who made you?'\n  - 'Hello!'"
        ]
    },
    "ai": {
        "patterns": [r"\bwhat is ai\b", r"\bartificial intelligence\b", r"\bai kya hai\b"],
        "replies": [
            "AI (Artificial Intelligence) is the simulation of human intelligence in machines. "
            "It includes ML, NLP, computer vision and more! 🤖",
            "AI enables machines to learn from data, reason, and make decisions — like me! 💡"
        ]
    },
    "creator": {
        "patterns": [r"\bwho made you\b", r"\bwho created you\b", r"\bkisne banaya\b"],
        "replies": ["I was built as part of the CodSoft AI Internship Task 1! 🎓",
                    "A budding AI developer made me during their CodSoft internship! 👨‍💻"]
    },
    "python": {
        "patterns": [r"\bpython\b"],
        "replies": ["Python is amazing! 🐍 It's the go-to language for AI and ML. I'm built with it!",
                    "Python + AI = ❤️. Easy syntax, powerful libraries like NumPy, Pandas, TensorFlow!"]
    },
    "codsoft": {
        "patterns": [r"\bcodsoft\b"],
        "replies": ["CodSoft is an awesome platform for learning and growing in tech! 🚀",
                    "CodSoft offers internships, projects, and networking opportunities for developers!"]
    },
    "feelings": {
        "patterns": [r"\bhow are you\b", r"\bkya haal\b", r"\bkaisa ho\b", r"\bare you ok\b"],
        "replies": ["I'm doing great, thanks for asking! 😄 How about you?",
                    "Feeling electric today! ⚡ How can I help you?"]
    }
}

import random

def get_response(user_input: str) -> str:
    user_input = user_input.lower().strip()

    if not user_input:
        return "Please say something! I'm listening 👂"

    for intent, data in responses.items():
        for pattern in data["patterns"]:
            if re.search(pattern, user_input):
                return random.choice(data["replies"])

    # Default fallback
    fallbacks = [
        "Hmm, I'm not sure about that. Try asking me something else! 🤔",
        "Interesting! But I don't have an answer for that yet. Type 'help' to see what I can do.",
        "I didn't quite understand that. Could you rephrase? 😊",
        "That's beyond my knowledge for now! I'm still learning. 📚"
    ]
    return random.choice(fallbacks)


def main():
    print("=" * 50)
    print("       🤖  CodBot — Rule-Based Chatbot       ")
    print("       CodSoft AI Internship — Task 1        ")
    print("=" * 50)
    print("Type 'quit' or 'exit' to stop.\n")

    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ["quit", "exit", "q"]:
                print("CodBot: Goodbye! Thanks for chatting! 👋")
                break
            if not user_input:
                continue
            response = get_response(user_input)
            print(f"CodBot: {response}\n")
        except KeyboardInterrupt:
            print("\nCodBot: Bye! Ctrl+C detected. Take care! 👋")
            break


if __name__ == "__main__":
    main()
