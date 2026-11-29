from project import (
  normalize_item,
  find_item,
  get_category,
  get_disposal_tip,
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
  assert get_category("broken glass") == is None

def test_get_disposal_tip():
  """Check tips for known and unkown items."""
  assert "sticker" in get_disposal_tip("banana peel")
  assert "don't Know" in get_disposal_tip("broken glass")
