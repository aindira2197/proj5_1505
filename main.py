questions = {
    "Python qaysi til": "dasturlash",
    "HTML nima": "markup",
    "CSS nima uchun": "style"
}

score = 0

for question, answer in questions.items():
    print(question)

    user_answer = input("Javob: ")

    if user_answer.lower() == answer:
        print("Togri")
        score += 1
    else:
        print("Xato")

print("Natija:", score)
