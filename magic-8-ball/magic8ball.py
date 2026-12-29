import random


def main():
    while True:
        question = input("Ask a yes-or-no question (or type quit to exit): ")
        if question.lower().strip() == "quit":
            print("Goodbye!")
            break
        else:
            reply = get_reply(question)
            print(reply)


def get_reply(question):
    try:
        question = question.strip()

        if len(question) < 2:
            return "Please enter a valid question."

        reply = random.choice(answers)
        return reply
    except IndexError:
        return "Error generating reply."


answers = [
    # Positive
    "Without a doubt.",
    "It's already decided.",
    "There's no question about it.",
    "Definitely yes.",
    "You can count on it.",
    # Tentatively positive
    "I think so.",
    "Most likely.",
    "Things look promising.",
    "The signs point to yes.",
    "Yes.",
    # Neutral
    "It's unclear. Try again.",
    "Ask again later.",
    "I'd rather keep that to myself.",
    "It's too soon to tell.",
    "Focus and ask again.",
    # Negative
    "Don't even think about it.",
    "My reply is no.",
    "From what I can tell, no.",
    "The outlook isn't good.",
    "I seriously doubt it.",
]

if __name__ == "__main__":
    main()
