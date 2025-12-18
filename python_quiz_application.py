# python_quiz_application.py
# Simple Python Quiz Application (CSS Quiz)

questions = (
    "Which CSS property is used to change the font type of text?",
    "What does the value italic in font-style do?",
    "Which of the following is a generic font family?",
    "What is the correct CSS syntax to apply multiple fallback fonts?",
    "Which value of font-style specifies artificially slanted text?",
    "In CSS, which property controls the thickness of text?"
)

options = (
    ("a. font-style", "b. font-family", "c. font-weight", "d. text-style"),
    ("a. Makes text bold", "b. Underlines the text", "c. Slants the text using a true italic font", "d. Increases font size"),
    ("a. Arial", "b. Georgia", "c. Comic Sans", "d. sans-serif"),
    ("a. font-family: Arial | sans-serif;", "b. font-family: Arial & sans-serif;", "c. font-family: Arial, sans-serif;", "d. font-family: Arial sans-serif;"),
    ("a. normal", "b. italic", "c. oblique", "d. bold"),
    ("a. font-thickness", "b. -style", "c. font-weight", "d. font-variant")
)

answers = ("b", "c", "d", "c", "c", "c")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("___________________________________________________________________________________________")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (a, b, c, d): ").lower()
    guesses.append(guess)

    if guess == answers[question_num]:
        score += 1
        print("CORRECT")
    else:
        print("INCORRECT")
        print(f"{answers[question_num]} is the correct answer")

    question_num += 1

print("++++++++++++++++++++++++++++++++++++++++++++++++")
print("                   RESULTS                      ")
print("++++++++++++++++++++++++++++++++++++++++++++++++")

print("answers: ", end=" ")
for answer in answers:
    print(answer, end=" ")
print()

print("guesses: ", end=" ")
for guess in guesses:
    print(guess, end=" ")
print()

score = int(score / len(questions) * 100)
print(f"Your score is: {score}%")
