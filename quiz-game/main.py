questions = [
    {
        "question": "What does API stand for?",
        "options": ["A. Application Programming Interface", "B. Advanced Program Input", "C. Automated Program Integration", "D. Application Process Integration"],
        "answer": "A"
    },
    {
        "question": "Which HTTP method is used to retrieve data?",
        "options": ["A. POST", "B. GET", "C. DELETE", "D. PUT"],
        "answer": "B"
    },
    {
        "question": "Which language is commonly used with FastAPI?",
        "options": ["A. Java", "B. C#", "C. Python", "D. PHP"],
        "answer": "C"
    },
    {
        "question": "What does JSON stand for?",
        "options": ["A. JavaScript Object Notation", "B. Java Source Open Network", "C. Java System Object Notation", "D. JSON System Open Network"],
        "answer": "A"
    },
    {
        "question": "Which tool is commonly used for version control?",
        "options": ["A. Git", "B. MySQL", "C. FastAPI", "D. React"],
        "answer": "A"
    }
]

score = 0

print("===== Tech Quiz Game =====")

for index, question in enumerate(questions, start=1):
    print(f"\nQuestion {index}")
    print(question["question"])

    for option in question["options"]:
        print(option)

    answer = input("Your answer: ").upper()

    if answer == question["answer"]:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! Correct answer: {question['answer']}")

print("\n===== Results =====")
print(f"Score: {score}/{len(questions)}")

percentage = (score / len(questions)) * 100

print(f"Percentage: {percentage:.0f}%")