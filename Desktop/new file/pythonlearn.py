print("shameem fairy")
import random
import datetime

quotes = [
    "Success is not final, failure is not fatal.",
    "Believe you can and you're halfway there.",
    "It always seems impossible until it’s done.",
    "Dream big. Start small. Act now.",
    "Your only limit is your mind."
]

def generate_quote():
    return random.choice(quotes)

def main():
    print("=== Daily Motivation ===")
    print(f"Today's Date: {datetime.date.today()}")
    print("\nYour Quote:")
    print(generate_quote())

if __name__ == "__main__":
    main()
