import random

ITEMS = {
    "plastic water bottle": {
        "category": "refundable",
        "tip": "Empty liquid, recycle with cap on.",
    },
    "pop can": {
        "category": "refundable",
        "tip": "Empty liquid and rinse.",
    },
    "glass bottle": {
        "category": "refundable",
        "tip": "Empty liquid, rinse, re-cap.",
    },
    "juice box": {
        "category": "refundable",
        "tip": "Place straw in garbage if plastic, compost if paper.",
    },
    "apple core": {
        "category": "compost",
        "tip": "Accepted in curbside compost bins; remove produce sticker.",
    },
    "banana peel": {
        "category": "compost",
        "tip": "Accepted in curbside compost bins; remove produce sticker.",
    },
    "stone fruit pit": {
        "category": "compost",
        "tip": "Accepted in curbside compost bins.",
    },
    "muffin wrapper": {
        "category": "compost",
        "tip": "Leftover crumbs are accepted.",
    },
    "tea bag": {
        "category": "compost",
        "tip": "Remove any plastic tags.",
    },
    "vegetable scraps": {
        "category": "compost",
        "tip": "Remove any stickers.",
    },
    "egg shell": {
        "category": "compost",
        "tip": "Crush to save space.",
    },
    "bones from meat": {
        "category": "compost",
        "tip": "Examples include chicken bones, fish bones, or drumsticks.",
    },
    "paper napkins": {
        "category": "compost",
        "tip": "Most napkins can go in compost rather than garbage.",
    },
    "leftover food": {
        "category": "compost",
        "tip": "Remove plastic wrap or foil and scrape food into the compost bin.",
    },
    "milk carton": {
        "category": "recycling",
        "tip": "Empty liquid, rinse, re-cap.",
    },
    "yogurt container": {
        "category": "recycling",
        "tip": "Rinse; put the plastic covering in garbage.",
    },
    "cardboard box": {
        "category": "recycling",
        "tip": "Collapse it to save space.",
    },
    "paper bag": {
        "category": "recycling",
        "tip": "Remove non-recyclable material and collapse it.",
    },
    "paper": {
        "category": "recycling",
        "tip": "Remove staples first.",
    },
    "tim hortons cups": {
        "category": "recycling",
        "tip": "Dump out leftover liquid.",
    },
    "starbucks cups": {
        "category": "recycling",
        "tip": "Dump out leftover liquid.",
    },
    "coffee cup sleeves": {
        "category": "recycling",
        "tip": "Fold to take up less space.",
    },
    "chip bag": {
        "category": "garbage",
        "tip": "Dump leftover chips into compost.",
    },
    "food wrapper": {
        "category": "garbage",
        "tip": "Plastic or foil wrappers cannot be recycled.",
    },
    "used paper towel": {
        "category": "garbage",
        "tip": "Compost only if no chemicals or contaminants are present.",
    },
    "plastic cutlery": {
        "category": "garbage",
        "tip": "Put leftover food in compost.",
    },
    "plastic bag": {
        "category": "garbage",
        "tip": "Check whether any contents can be composted.",
    },
    "gum": {
        "category": "garbage",
        "tip": "It cannot be composted even though it is technically food.",
    },
    "battery": {
        "category": "special disposal",
        "tip": (
            "Bring it to a designated drop-off location; "
            "TRU does not offer one."
        ),
    },
    "electronics": {
        "category": "special disposal",
        "tip": (
            "Bring it to a designated drop-off location; "
            "TRU does not offer one."
        ),
    },
}


QUIZ_DATA = [
    {
        "question": "What bin does a plastic water bottle go into?",
        "options": ["A. Refundable", "B. Compost", "C. Garbage",
                    "D. Recycling", "E. Special Disposal"],
        "answer": "A",
    },
    {
        "question": "What bin does a pop can go into?",
        "options": ["A. Refundable", "B. Compost", "C. Garbage",
                    "D. Recycling", "E. Special Disposal"],
        "answer": "A",
    },
    {
        "question": "What bin does a glass bottle go into?",
        "options": ["A. Refundable", "B. Compost", "C. Garbage",
                    "D. Recycling", "E. Special Disposal"],
        "answer": "A",
    },
    {
        "question": "What bin does an apple core go into?",
        "options": ["A. Refundable", "B. Compost", "C. Garbage",
                    "D. Recycling", "E. Special Disposal"],
        "answer": "B",
    },
    {
        "question": "What bin does a banana peel go into?",
        "options": ["A. Refundable", "B. Compost", "C. Garbage",
                    "D. Recycling", "E. Special Disposal"],
        "answer": "B",
    },
    {
        "question": "What bin does a yogurt container go into?",
        "options": ["A. Refundable", "B. Compost", "C. Garbage",
                    "D. Recycling", "E. Special Disposal"],
        "answer": "D",
    },
    {
        "question": "What bin does a cardboard box go into?",
        "options": ["A. Refundable", "B. Compost", "C. Garbage",
                    "D. Recycling", "E. Special Disposal"],
        "answer": "D",
    },
    {
        "question": "What bin does a food wrapper go into?",
        "options": ["A. Refundable", "B. Compost", "C. Garbage",
                    "D. Recycling", "E. Special Disposal"],
        "answer": "C",
    },
    {
        "question": "What bin does a plastic bag go into?",
        "options": ["A. Refundable", "B. Compost", "C. Garbage",
                    "D. Recycling", "E. Special Disposal"],
        "answer": "C",
    },
    {
        "question": "What bin does a battery go into?",
        "options": ["A. Refundable", "B. Compost", "C. Garbage",
                    "D. Recycling", "E. Special Disposal"],
        "answer": "E",
    },
]


def normalize_item(text):
    """Return lowercase text with extra whitespace removed."""
    return " ".join(text.lower().split())


def find_item(text):
    """Return item information or None if it is not found."""
    return ITEMS.get(normalize_item(text))


def get_category(text):
    """Return an item's disposal category or None."""
    item = find_item(text)
    return item["category"] if item is not None else None


def get_disposal_tip(text):
    """Return an item's disposal tip or an unknown-item message."""
    item = find_item(text)
    if item is None:
        return "Sorry, I do not know that item yet."
    return item["tip"]


def validate_choice(choice, valid_choices):
    """Return whether choice is a valid quiz option letter."""
    choice = choice.strip().upper()
    choice = choice.split(".", 1)[0]
    return choice in valid_choices


def get_feedback(score, total):
    """Return feedback for a quiz score."""
    if total == 0:
        return "No quiz completed yet."

    percentage = score / total * 100

    if percentage == 100:
        return "Excellent work!"
    if percentage >= 80:
        return "Great job!"
    if percentage >= 50:
        return "Good effort! Keep practicing."
    return "Keep learning about waste sorting."


def display_summary(score, total):
    """Display the user's quiz results."""
    print("\n--- Quiz Summary ---")

    if total == 0:
        print("No quiz completed yet.")
        return

    percentage = score / total * 100
    print("Total questions:", total)
    print("Correct answers:", score)
    print("Incorrect answers:", total - score)
    print("Percentage:", round(percentage, 2), "%")
    print("Feedback:", get_feedback(score, total))


def display_question(question):
    """Display a quiz question and its options."""
    print(question["question"])
    for option in question["options"]:
        print(" " + option)


def check_answer(question, user_input):
    """Return whether the user's answer matches the correct answer."""
    letter = user_input.strip().upper()
    letter = letter.split(".", 1)[0]
    return letter == question["answer"].strip().upper()


def calculate_score(results):
    """Return correct count, total count, and percentage."""
    total = len(results)
    correct = sum(results)
    percentage = round(correct / total * 100, 1) if total else 0
    return correct, total, percentage


def suggest_alternative(question, choice):
    """Return a hint for an incorrect answer."""
    choice = choice.strip().upper().split(".", 1)[0]
    correct = question["answer"].strip().upper()

    if choice not in ["A", "B", "C", "D", "E"]:
        return "Try picking a letter from the available options."

    if choice < correct:
        return f"Not quite. The answer comes after {choice}."
    if choice > correct:
        return f"Not quite. The answer comes before {choice}."
    return "Not quite. Check the remaining options."


def run_quiz(quiz_data, num_questions=5):
    """Run a quiz and return the list of correct/incorrect results."""
    num_questions = min(num_questions, len(quiz_data))
    questions = random.sample(quiz_data, num_questions)
    results = []

    for question in questions:
        display_question(question)

        valid_choices = [
            option.split(".", 1)[0].strip()
            for option in question["options"]
        ]

        while True:
            answer = input("Your answer: ")
            if validate_choice(answer, valid_choices):
                break
            print("Please enter a valid letter.")

        correct = check_answer(question, answer)
        results.append(correct)

        if correct:
            print("Correct!")
        else:
            print(suggest_alternative(question, answer))
            print("Correct answer:", question["answer"])

    correct, total, percentage = calculate_score(results)
    print(f"You got {correct} out of {total} ({percentage:.1f}%).")
    display_summary(correct, total)
    return results


def main():
    """Let the user look up an item, take the quiz, or exit."""
    while True:
        print("\n--- Waste Sorting Helper ---")
        print("1. Look up an item's disposal information")
        print("2. Take the quiz")
        print("3. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            item_name = input("Enter the item name: ")
            item = find_item(item_name)

            if item is None:
                print(get_disposal_tip(item_name))
            else:
                print("Category:", item["category"])
                print("Tip:", item["tip"])

        elif choice == "2":
            run_quiz(QUIZ_DATA)

        elif choice == "3":
            print("Goodbye!")
            break

        else:
            print("Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
