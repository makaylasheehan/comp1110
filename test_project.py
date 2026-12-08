from project import (
  normalize_item,
  find_item,
  get_category,
  get_disposal_tip,
  validate_choice,
  get_feedback,
  display_summary,
  QUIZ_DATA,
  generate_question,
  check_answer,
  calculate_score,
  suggest_alternative,
  run_quiz
)

def test_normalize_item():
  """Check that spaces get cleaned up and capital letters become lowercase."""
  assert normalize_item(" Banana Peel  ") == "banana peel"
  assert normalize_item("") == ""

def test_find_item():
  """Check that existing items are found and items not in dictionary return None."""
  assert find_item("BATTERY")["category"] == "special disposal"
  assert find_item("broken glass") is None

def test_get_category():
  """Check categories for known and unknown items."""
  assert get_category("banana peel") == "compost"
  assert get_category("pop can") == "refundable"
  assert get_category("broken glass") is None

def test_get_disposal_tip():
  """Check tips for known and unkown items."""
  assert "sticker" in get_disposal_tip("banana peel")
  assert "do not know" in get_disposal_tip("broken glass")

def test_validate_choice():
  """Check valid and invalid user choices."""
  valid_choices =["1","2","3","4","5"]
  
  assert validate_choice("1", valid_choices) == True
  assert validate_choice("5", valid_choices) == True
  assert validate_choice("8", valid_choices) == False
  assert validate_choice("", valid_choices) == False
  assert validate_choice(" 2 ", valid_choices) == True

def test_get_feedback():
  """Check feedback for different quiz scores."""
  assert get_feedback(5,5) == "Excellent work!"
  assert get_feedback(4,5) == "Great job!"
  assert get_feedback(3,5) == "Good effort! Keep practicing."
  assert get_feedback(1,5) == "Keep learning about waste sorting."
  assert get_feedback(0,0) == "No quiz completed yet."

def test_display_summary(capsys):
  """Check that the correct quiz summary is displayed."""
  display_summary(4,5)
  
  captured = capsys.readouterr()
  assert"Total questions: 5" in captured.out
  assert"Correct answers: 4" in captured.out
  assert"Incorrect answers: 1" in captured.out
  assert"Percentage: 80.0 %" in captured.out
  assert"Great job!" in captured.out
  
def test_generate_question():
  ''' check if questions and options from dict is displayed'''
  q =  QUIZ_DATA[0]
  question, options = generate_question(q)
  assert question == q["question"]
  assert options == q["options"]
  
def test_check_answer():
  ''' check if user answer give correct output'''
  q = QUIZ_DATA[0]
  assert check_answer(q, 'A') == True
  assert check_answer(q, 'a') == True
  assert check_answer(q, ' A') == True
  assert check_answer(q, 'A.') == True
  assert check_answer(q, 'A. refundable') == True

  assert check_answer(q, 'B') == False
  assert check_answer(q, 'c') == False
  assert check_answer(q, ' D') == False
  assert check_answer(q, '') == False

def test_calculate_score():
  ''' check if user results are recorded and score, total and percent is calculated correctly'''
  assert calculate_score([]) == (0, 0, 0)
  assert calculate_score([True, True, True]) == (3, 3, 100)
  assert calculate_score([True, False, True, False]) == (2, 4, 50)
  assert calculate_score([False, False]) == (0, 2, 0)
  assert calculate_score([False, True, True]) == (2, 3, 67)

def test_suggest_alternative():
  ''' check if output is correct for user's answer '''
  q = QUIZ_DATA[4]
  assert suggest_alternative(q, "B") == None
  assert suggest_alternative(q, "A") == 'Not quite the answer comes before B'
  assert suggest_alternative(q, "M") == 'Try picking a letter from your list of options'
  assert suggest_alternative(q, "C") == 'Not quite the answer comes after B'

def test_run_quiz(monkeypatch, capsys):
  ''' check if function runs as excepted with other functions'''
  answers = inter(["A", "B", "C", "D", "E"])
  monkeypatch.setattr("builtins.input", lambda _: next(answers))

  run_quiz()

  output = capsys.readouterrr().out
  assert "Total questions:" in output
  assert "Correct answers:" in output
  assert ""




