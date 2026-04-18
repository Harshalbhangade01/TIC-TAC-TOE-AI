import re
import random

responses = {
    "greet": {
        "patterns": [r"\bhello\b", r"\bhi\b", r"\bhey\b", r"\bnamaste\b", r"\bhola\b"],
        "replies": ["Hello! How can I help you today?",
                    "Hi there! What can I do for you?",
                    "Hey! Nice to meet you!"]
    },
    "goodbye": {
        "patterns": [r"\bbye\b", r"\bgoodbye\b", r"\bsee you\b", r"\btatata\b", r"\balvida\b"],
        "replies": ["Goodbye! Have a great day!",
                    "See you later! Take care!",
                    "Bye! Come back anytime!"]
    },
    "thanks": {
        "patterns": [r"\bthank(s| you)\b", r"\bshukriya\b", r"\bdhanyawad\b"],
        "replies": ["You're welcome!", "Happy to help!", "Anytime!"]
    },
    "name": {
        "patterns": [r"\bwhat.*(your name|you called)\b", r"\bwho are you\b", r"\btumhara naam\b"],
        "replies": ["I'm CodBot, your AI assistant!",
                    "My name is CodBot!"]
    },
    "age": {
        "patterns": [r"\bhow old\b", r"\bwhat.*age\b", r"\btumhari umar\b"],
        "replies": ["I'm ageless — I run on Python!",
                    "I was born when this program started!"]
    },
    "weather": {
        "patterns": [r"\bweather\b", r"\bmausam\b", r"\brain\b", r"\btemperature\b"],
        "replies": ["I can't check live weather, but I hope it's nice outside!",
                    "Try a weather app for live updates."]
    },
    "joke": {
        "patterns": [r"\bjoke\b", r"\bfunny\b", r"\blaugh\b", r"\bmaza\b"],
        "replies": [
            "Why do programmers prefer dark mode? Because light attracts bugs!",
            "I told my computer I needed a break. Now it keeps sending ads!",
            "Why did the AI go to school? To improve itself!"
        ]
    },
    "help": {
        "patterns": [r"\bhelp\b", r"\bsupport\b", r"\bwhat can you do\b", r"\bkya kar sakte\b"],
        "replies": [
            "I can chat, tell jokes, and answer basic questions. Try asking something!"
        ]
    },
    "ai": {
        "patterns": [r"\bwhat is ai\b", r"\bartificial intelligence\b", r"\bai kya hai\b"],
        "replies": [
            "AI means machines that can think and learn like humans.",
            "AI helps computers make decisions and learn from data."
        ]
    },
    "creator": {
        "patterns": [r"\bwho made you\b", r"\bwho created you\b", r"\bkisne banaya\b"],
        "replies": ["I was built for a CodSoft internship project.",
                    "A developer created me using Python."]
    },
    "python": {
        "patterns": [r"\bpython\b"],
        "replies": ["Python is great for AI and development.",
                    "Python is simple and powerful."]
    },
    "codsoft": {
        "patterns": [r"\bcodsoft\b"],
        "replies": ["CodSoft provides great internship opportunities.",
                    "CodSoft helps developers grow."]
    },
    "feelings": {
        "patterns": [r"\bhow are you\b", r"\bkya haal\b", r"\bkaisa ho\b", r"\bare you ok\b"],
        "replies": ["I'm doing great! How about you?",
                    "I'm fine and ready to help you."]
    }
}

def get_response(user_input):
    user_input = user_input.lower().strip()

    if not user_input:
        return "Please say something"

    for data in responses.values():
        for pattern in data["patterns"]:
            if re.search(pattern, user_input):
                return random.choice(data["replies"])

    return random.choice([
        "I didn't understand that",
        "Try asking something else",
        "I'm still learning",
        "Can you rephrase that"
    ])


def main():
    print("CodBot Chatbot")
    print("Type exit to quit")

    while True:
        try:
            user_input = input("You: ").strip()
            if user_input.lower() in ["exit", "quit"]:
                print("CodBot: Goodbye")
                break
            if not user_input:
                continue
            response = get_response(user_input)
            print("CodBot:", response)
        except KeyboardInterrupt:
            print("\nCodBot: Goodbye")
            break


if __name__ == "__main__":
    main()