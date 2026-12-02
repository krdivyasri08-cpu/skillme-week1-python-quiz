import random

def load_questions(path):
    questions = []

    with open(path, "r") as file:
        for line in file:
            line = line.strip()

            if "|" in line:
                question, answer = line.split("|", 1)

                questions.append({
                    "question": question.strip(),
                    "answer": answer.strip()
                })

    return questions


def ask_question(q):
    print("\n" + q["question"])
    user_answer = input("Your answer: ")

    return user_answer.strip().lower() == q["answer"].strip().lower()


def run_quiz():
    questions = load_questions("questions.txt")

    if not questions:
        print("No questions found!")
        return

    random.shuffle(questions)

    score = 0
    wrong_answers = []

    print("\n===== PYTHON QUIZ GAME =====")

    total = int(input("How many questions do you want to answer? "))

    total = min(total, len(questions))

    for q in questions[:total]:
        if ask_question(q):
            print("Correct!")
            score += 1
        else:
            print("Incorrect!")
            wrong_answers.append(q)

    percentage = (score / total) * 100

    print("\n===== QUIZ RESULT =====")
    print("Total Questions:", total)
    print("Correct Answers:", score)
    print("Wrong Answers:", total - score)
    print("Percentage:", percentage, "%")

    if wrong_answers:
        print("\nQuestions you got wrong:")
        for q in wrong_answers:
            print(q["question"])
            print("Correct Answer:", q["answer"])

    again = input("\nPlay again? (y/n): ").lower()

    if again == "y":
        run_quiz()
    else:
        print("Thank you for playing!")


run_quiz()