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
    "tip": "Place straw in garbage if plastic, compost if paper."
  },
  "apple core": {
    "category": "compost",
    "tip": "Accepted in curbside compost bins as well, remove produce sticker.",
  },
  "banana peel": {
    "category": "compost",
    "tip": "Accepted in curbside compost bins as well, remove produce sticker.", 
  },
  "stone fruit pit": {
    "category": "compost",
    "tip": "Accepted in curbside compost bins as well.",
  },
  "muffin wrapper": {
    "category": "compost",
    "tip": "Leftover crumbs accepted."
  },
  "tea bag": {
    "category": "compost",
    "tip": "Remove any plastic tags."
  },
  "vegetable scraps": {
    "category": "compost",
    "tip": "Remove any stickers."
  },
  "egg shell": {
    "category": "compost",
    "tip": "Crush to save space."
  },
  "bones from meat": {
    "category": "compost",
    "tip": "Examples include chicken bones, fish bones, or drumsticks."
  },
  "paper napkins": {
    "category": "compost",
    "tip": "Most napkins can go in compost rather than garbage."
  },
  "leftover food": {
    "category": "compost",
    "tip": "Remove any plastic wrap or foil and scrape into compost bin."
  },
    "milk carton": {
    "category": "recycling",
    "tip": "Empty liquid, rinse, re-cap.",
  },
  "yogurt container": {
    "category": "recycling",
    "tip": "Rinse, throw plastic covering in garbage."
  },
  "cardboard box": {
    "category": "recycling",
    "tip": "Collapse to its smallest form to save space."
  },
  "paper bag": {
    "category": "recycling",
    "tip": "Remove any non-recyclable material and collapse to save space."
  },
  "paper": {
    "category": "recycling",
    "tip": "Remove any staples first."
  },
  "tim hortons cups": {
    "category": "recycling",
    "tip": "Dump out leftover liquid."
  },
  "starbucks cups": {
    "category": "recycling",
    "tip": "Dump out leftover liquid."
  },
  "coffee cup sleeves": {
    "category": "recycling",
    "tip": "Fold to take up less space."
  },
  "chip bag": {
    "category": "garbage",
    "tip": "Dump leftover chips into compost."
  },
  "food wrapper": {
    "category": "garbage",
    "tip": "Plastic or foil wrappers can't be recycled."
  },
  "used paper towel": {
    "category": "garbage",
    "tip": "Can be put in compost if chemicals are not present."
  },
  "plastic cutlery": {
    "category": "garbage",
    "tip": "Put any leftover food in compost."
  },
  "plastic bag": {
    "category": "garbage",
    "tip": "Verify if any contents can be put in compost."
  },
  "gum": {
    "category": "garbage",
    "tip": "Cannot be composted although technically food."
  },
  "battery": {
    "category": "special disposal",
    "tip": (
      "Must be brought to designated drop-off location, "
      "which TRU does not offer."
    ),
  },
  "electronics": {
    "category": "special disposal",
    "tip": (
      "Must be brought to designated drop-off location, "
      "which TRU does not offer."
    ),
  },
}

def normalize_item(text):
  """Return text in lowercase with extra spaces removed."""
  return " ".join(text.lower().split())


def find_item(text):
  """Return the item's info from dictionary or None if it is not found in dictionary."""
  name = normalize_item(text)
  return ITEMS.get(name)


def get_category(text):
  """Return the item's disposal category, or None if it is not found in dictionary."""
  item = find_item(text)
  if item is None: 
    return None
  return item["category"]


def get_disposal_tip(text):
  """Return the item's disposal tip, or a message if it is not found in dictionary."""
  item = find_item(text)
  if item is None:
    return "Sorry, I do not know that item yet."
  return item["tip"]
    

def validate_choice (choice,valid_choices):
   """Check whether the user's choice is valid."""
   choice = choice.strip()
   if choice in valid_choices:
     return True
   else:
     return False

def get_feedback(score, total):
  """Return feedback based on the user's quiz score."""
  if total == 0:
     return "No quiz completed yet."
  percentage = (score / total)*100
   
  if percentage ==100:
    return "Excellent work!"
  elif percentage >= 80:
    return "Great job!"
  elif percentage >=50:
      return "Good effort! Keep practicing."
  else:
      return "Keep learning about waste sorting."


def display_summary(score, total):
  """Display the user's quiz results and feedback."""
  print("\n--- Quiz Summary---")
  if total == 0:
    print("No quiz completed yet")
  else:
    percentage = (score/total)*100
    print("Total questions:", total)
    print("Correct answers:",score)
    print("Incorrect answers:",total-score)
    print("Percentage:",round(percentage,2),"%")
    print("Feedback:", get_feedback(score, total))


QUIZ_DATA = [
  {
    "question": "What bin does a plastic water bottle go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "A"
  },
  {
    "question": "What bin does a pop can go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "A"
  },
  {
    "question": "What bin does a glass bottle go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "A"
  },
  {
    "question": "What bin does a juice box go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "A"
  },
  {
    "question": "What bin does an apple core go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "B"
  },
  {
    "question": "What bin does a banana peel go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "B"
  },
  {
    "question": "What bin does a tea bag go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "B"
  },
  {
    "question": "What bin does a paper napkin go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "B"
  },
  {
    "question": "What bin does a yogurt container go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "D"
  },
  {
    "question": "What bin does a cardboard box go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "D"
  },
  {
    "question": "What bin does a paper bag go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "D"
  },
  {
    "question": "What bin does a starbucks cup go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "D"
  },
  {
    "question": "What bin does a piece of gum go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "C"
  },
  {
    "question": "What bin does a food wrapper go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "C"
  },
  {
    "question": "What bin does a plastic cutlery go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "C"
  },
  {
    "question": "What bin does a plastic bag go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "C"
  },
  {
    "question": "What bin does a battery go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "E"
  },
  {
    "question": "What bin does an electronic device go into?",
    "options": ["A. Refundable", "B. Compost", "C. Garbage", "D. Recycling", "E. Special Disposal"],
    "answer": "E"
  },
]

def generate_question(question):
  ''' displays question dict from list and returns'''
  print(question["question"])
  for option in question["options"]:
    print(" " + option)
  return question

def check_answer(question, user_input):
  ''' returns true if input is the same as answer'''
  letter = user_input.strip().upper()
  if "." in letter:
      letter = letter.split(".", 1)[0]
  return letter == question["answer"].strip().upper()

def calculate_score(count):
  ''' calculates correct, total and percent right from results '''
  total = 5
  percent = round(count / total * 100, 1)
  return {'count': count, 'total' :total, 'percent' :percent}

def suggest_alternative(question, user_input):
  ''' gives a hint to the correct answer'''
  choice = user_input.strip().upper().split(".", 1)[0]
  correct = question['answer'].strip().upper()
  
  if choice not in ['A', 'B', 'C', 'D', 'E']:
      print(f'Try picking a letter from your list of options')
  if choice < correct:
      print(f'Not quite the answer comes after {choice}')
  print(f'Not quite the answer comes before {choice}')

def run_quiz(QUIZ_DATA, num_question=5):
    ''' runs quiz, gives hints and reports score '''
    num_question = min(num_question, len(QUIZ_DATA))
    questions = random.sample(QUIZ_DATA, num_question)
    results = []
    count = 0

    for question in questions:
        generate_question(question)

        answer = input("Your answer: ")
        answer_bool = check_answer(question, answer)
        if answer_bool is True:
           count = count + 1
           print("Great job!")
        if answer_bool is False:
            suggest_alternative(question, answer)
            answer = input("Guess again: ")
            answer_bool = check_answer(question, answer)
            if answer_bool is True:
                count = count + 1
                print("Great job!")
            if answer_bool is False:
                print(f"Correct answer was {question['answer']}")


        
    final_score= calculate_score(count)
    print(f"You got {final_score['count']} out of {final_score['total']} ({final_score['percent']:.1f}%).")
    return final_score


def main():
    """Let the user look up an item, view categories, take the quiz, review results, or exit."""
    score = 0
    total = 0

    while True:
        print("\n--- Waste Sorting Helper ---")
        print("1. Look up an item's disposal information")
        print("2. Take the quiz")
        print("3. View waste categories")
        print("4. Review quiz results")
        print("5. Exit")

        choice = input("Choose an option: ").strip()

        if not validate_choice(choice, ["1", "2", "3", "4", "5"]):
            print("Please choose a number from 1 to 5.")
            continue

        if choice == "1":
            item_name = input("Enter the item name: ")
            item = find_item(item_name)

            if item is None:
                print(get_disposal_tip(item_name))
            else:
                print("Category:", item["category"])
                print("Tip:", item["tip"])

        elif choice == "2":
            results = run_quiz(QUIZ_DATA)
            score, total, percent = calculate_score(results)

        elif choice == "3":
            print("\n--- Waste Categories ---")
            categories = sorted(set(item["category"] for item in ITEMS.values()))

            for category in categories:
                print(category.capitalize())

        elif choice == "4":
            display_summary(score, total)

        elif choice == "5":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
