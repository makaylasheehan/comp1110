# EcoSort

#### Interactive app: https://ai.studio/apps/a48b2d91-fdcd-40cf-96d6-102bc2dcadbe
#### Team 9: Makayla, Luke, Malik - COMP 1110, Fall 2026
#### Repository: https://github.com/makaylasheehan/comp1110

## Description
EcoSort is an app created using python to aid users in deciding how to properly dispose of their waste such as food, packaging, bottles, scraps, recyclables, compostables, and other garbage. This is an important topic to touch on since contaminating recyclables or sending recyclables to a landfill are prominent issues in the world in terms of waste management and conservation. 

Users can input their item, search the dictionary, view the waste categories, take an interactive quiz and review their results. When searching for an item, its corresponding waste category will be displayed which is taken from the dictionary of 30 items that was created to cover the most important, common or useful items. A short sentence or two tip will also be displayed to the user to ensure they are able to successfully dispose of their waste with any special instructions such as rinsing out a milk carton. Items are not sensitive to capital letters or spaces and unknown items do not crash the system, instead a polite message is displayed. 

The interactive quiz asks questions based on sorting, will check each answer, gives a hint for any wrong answers, and returns a score with feedback at the end. EcoSort is specifically aimed towards TRU students as it used the TRU waste sorting bins as well as the City of Kamloops Waste Management website to use the most reliable guidance for those in Kamloops attending TRU. 

## The files
project.py - what main() does, and what each of your functions is for.

Contains the complete ITEMS dictionary containing 30 items paired with the items specific disposal category as well as a tip with special instructions. The dictionary is followed by 4 functions written by Luke, normalize_item(), which cleans up what the user wrote including extra spaces or capitals. Followed by find_item(), which looks up the now "normalized" or formatted item that was entered by the user. After this comes get_category() which grabs the category where the user should dispose of their item. Lastly is get_disposal_tip() which returns the tip for the user involving any special instruction needed to dispose of their item.

For the quiz portion, there is a dictionary of multiple choice questions for the quiz (18 to be exact) including the answers for each, a generate_question function that pulls a question from the dictionary and returns it, check_answer that takes the user input strips it to just the letter and compares that to the answer and returns true or false, calculate_score function that looks at the results dictionary and returns how many questions correct how many questions asked and the percentage of questions answered correctly, suggest_alternative function takes the user's answer and gives suggestions on answer format and hints to what letter the answer is and a run_quiz function that combines that functions listed above takes the user's answer then after 5 question gives a summery of the results of the quiz

test_project.py - what each check tests.
Contains one test for each of the 4 functions written by Luke, test_normalize_item(), test_get_category(), test_find_item(), and test_get_category(). These tests check for capital letters, unnecessary spaces, as well as for items that may not be in the dictionary. 

Contains a test for 4 functions written by Makayla. test_generate_question checks if questions and options from QUIZ_DATA is displayed, test_check_answer checks if user answer gives the correct output, test_calculate_score checks if user results are recorded and score, total and percent is calculated correctly, test_suggest_alternative checks if output is correct for user's answer.

requirements.txt - which libraries, and why you need them.
Contains a message stating that no external libraries were needed, and only the standard python library was used.
data/ - what is in it and where it came from.

## Design decisions
Why a dictionary here, why a list there, what you tried first and abandoned.
This is the section I read most closely. Explain your reasoning, not just your
structure.
A dictionary was used to hold all of the items since it was necessary for the item database to have items paired up with a category and a tip. Tuples, sets, or lists would not work for this since they don't have the ability to have this key-value relationship. Since it is a dictionary, the program is also capable of searching for an item by name instead of having to look through the list one by one. To further enhance the success of this dictionary, all items are held as completely lowercase with no added spaces on each end. Since a user may not put in an item name in this exact format, we decided to add a function that would strip away any capital letters or unnecessary spaces to make it all uniform. This was done using the normalize_item() function directly after the dictionary. 

One problem that we discovered is that although all generic and most common items that users would need access to were added, some items still may not exist in our dictionary. To ensure that the code would not crash when this arises, find_item() returns None if the item does not exist instead of crashing or causing an error. Furthermore, get_category() and get_disposal_tip() both check for None first, to make sure the code doesn't crash following an unknown item entry. 

A dictionary was also used for the storage of the questions because the questions can be paired with the options of the multiple answers and the answers with the key-value pairs, a list or set would need to have separate lists for question, answer which have the potential of getting mixed up while a dictionary keeps them together.

## How to run it 
pip install -r requirements.txt
python3 project.py

## How to run the tests
pytest test_project.py

## Known limitations 
What it does not handle yet. Saying so scores better than staying quiet about it. 
Since a dictionary or any type of list for that matter is limited to the amount of items you add to it, any items that may not be as common or are more specific do not appear in the database. We took items from the City of Kamloops waste management website that we thought to be the most useful, but due to the shear amount of possible items, there are some that will return "None" to the user. 

## Individual contributions

Luke - normalize_item(), find_item(), get_category(), get_disposal_tip(), and the ITEMS dictionary. 

Makayla - generate_question(), check_answer(), calculate_score(), suggest_alternative(), run_quiz and QUIZ_DATA dictionary

Malik - validate_choice(), get_feedback(), display_summary(), corresponding pytest tests, and main menu integration.

## Sources
Course notes and assignments.

https://www.python.org/

https://www.learnpython.org/

App generated using Google AI Studio

https://www.kamloops.ca/city-services/recycling-garbage-organics

