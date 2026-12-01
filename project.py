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
    "tip": "accepted in curbside compost bins as well, remove produce sticker.",
  },
  "banana peel": {
    "category": "compost",
    "tip": "accepted in curbside compost bins as well, remove produce sticker.", 
  },
  "stone fruit pit": {
    "category": "compost",
    "tip": "accepted in curbside compost bins as well.",
  },
  "muffin wrapper": {
    "category": "compost",
    "tip": "leftover crumbs accepted."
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
    "tip": "Examples include chickens bones, fish bones, or drumsticks."
  },
  "paper napkins": {
    "category": "compost",
    "tip": "most napkins can go in compost rather then garbage."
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
  "tim hortans cups": {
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
    "tip": "Must be brought to designated drop-off location which TRU does not offer."
  },
  "electronics": {
    "category": "special disposal",
    "tip": "Must be brought to designated drop-off location which TRU does not offer."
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
    

quiz_data = [
  {
    "question": "What bin does a plastic water bottle go into?",
    "options": ["A. Refunadble", "B. Compost", "C. Garbage", "D. Special Disposal"],
    "answer": "A"
  },
  {
    "question": "What bin does a pop can go into?",
    "options": ["A. Refunadble", "B. Compost", "C. Garbage", "D. Special Disposal"],
    "answer": "A"
  },
]

def generate_question()

def check_answer()

def calculate_score()

def suggest_alternative()

