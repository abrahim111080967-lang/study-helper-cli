import json
import os
import random
import time

DATA_FILE = "flashcards.json"


def load_data():
    if not os.path.exists(DATA_FILE):
        return {"cards": [], "wrong_cards": []}
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        try:
            data = json.load(f)
            if not isinstance(data, dict):
                return {"cards": [], "wrong_cards": []}
            data.setdefault("cards", [])
            data.setdefault("wrong_cards", [])
            return data
        except json.JSONDecodeError:
            return {"cards": [], "wrong_cards": []}


def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def add_card(data):
    subject = input("\nSubject / المادة: ").strip()
    question = input("Question / السؤال: ").strip()
    answer = input("Answer / الجواب: ").strip()

    if not subject or not question or not answer:
        print("All fields are required. / لازم تعبي كل الحقول.")
        return

    card = {
        "id": int(time.time() * 1000),
        "subject": subject,
        "question": question,
        "answer": answer,
    }
    data["cards"].append(card)
    save_data(data)
    print("Card saved! / تم حفظ البطاقة بنجاح.")


def list_subjects(cards):
    return sorted({card["subject"] for card in cards})


def choose_subject(cards):
    subjects = list_subjects(cards)
    if not subjects:
        return None
    print("\nAvailable subjects / المواد المتوفرة:")
    print("0. All subjects / كل المواد")
    for i, subj in enumerate(subjects, start=1):
        print(f"{i}. {subj}")
    choice = input("Choose number / اختر الرقم: ").strip()
    if choice == "0":
        return "ALL"
    if choice.isdigit():
        idx = int(choice) - 1
        if 0 <= idx < len(subjects):
            return subjects[idx]
    print("Invalid choice. / اختيار غير صحيح.")
    return None


def run_quiz(data, review_wrong=False):
    if review_wrong:
        pool = list(data["wrong_cards"])
        if not pool:
            print("\nNo missed cards to review! / ما عندك أخطاء محفوظة للمراجعة.")
            return
    else:
        if not data["cards"]:
            print("\nNo cards yet. Add some first! / ما في بطاقات بعد، أضف بطاقة أول.")
            return
        selected = choose_subject(data["cards"])
        if selected is None:
            return
        if selected == "ALL":
            pool = list(data["cards"])
        else:
            pool = [c for c in data["cards"] if c["subject"] == selected]

    random.shuffle(pool)
    score = 0
    total = len(pool)

    print(f"\nStarting quiz ({total} cards)...")
    for idx, card in enumerate(pool, start=1):
        print(f"\n[{idx}/{total}] ({card['subject']})")
        print(f"Q: {card['question']}")
        input("Press Enter to show answer / اضغط Enter لعرض الجواب...")
        print(f"A: {card['answer']}")

        while True:
            result = input("Did you get it right? (y/n): ").strip().lower()
            if result in ("y", "n"):
                break
            print("Please enter y or n.")

        card_id = card.get("id")
        if result == "y":
            score += 1
            if review_wrong:
                data["wrong_cards"] = [
                    c for c in data["wrong_cards"] if c.get("id") != card_id
                ]
        else:
            already_saved = any(
                c.get("id") == card_id for c in data["wrong_cards"]
            )
            if not already_saved:
                data["wrong_cards"].append(card)

    save_data(data)
    percentage = (score / total) * 100
    print(f"\nScore: {score}/{total} ({percentage:.0f}%)")
    if review_wrong:
        print(f"Remaining missed cards: {len(data['wrong_cards'])}")


def view_wrong_cards(data):
    wrong = data["wrong_cards"]
    if not wrong:
        print("\nNo missed cards saved! / ما في أسئلة خاطئة محفوظة.")
        return
    print(f"\nMissed cards ({len(wrong)}):")
    for i, card in enumerate(wrong, start=1):
        print(f"{i}. [{card['subject']}] {card['question']} -> {card['answer']}")


def countdown(minutes, label):
    total_seconds = int(minutes * 60)
    if total_seconds <= 0:
        print("Duration must be at least 1 second.")
        return
    print(f"\n{label} started ({minutes} min). Press Ctrl+C to stop.")
    try:
        while total_seconds > 0:
            mins, secs = divmod(total_seconds, 60)
            print(f"\rTime left: {mins:02d}:{secs:02d}", end="", flush=True)
            time.sleep(1)
            total_seconds -= 1
        print(f"\n{label} finished! / انتهى الوقت!")
    except KeyboardInterrupt:
        print(f"\n{label} stopped early.")


def pomodoro_timer():
    print("\nFocus Timer (25 min study / 5 min break)")
    print("1. Start Study (25 min)")
    print("2. Start Break (5 min)")
    print("3. Custom minutes")
    choice = input("Choose / اختر: ").strip()
    if choice == "1":
        countdown(25, "Study session")
    elif choice == "2":
        countdown(5, "Break")
    elif choice == "3":
        raw = input("Enter minutes: ").strip()
        try:
            mins = float(raw)
            if mins <= 0:
                print("Please enter a positive number.")
                return
            countdown(mins, "Custom timer")
        except ValueError:
            print("Invalid number.")
    else:
        print("Invalid choice.")


def main():
    data = load_data()
    while True:
        print("\n=== Study Helper CLI ===")
        print(f"Cards: {len(data['cards'])} | Missed: {len(data['wrong_cards'])}")
        print("1. Add flashcard / إضافة بطاقة")
        print("2. Start random quiz / بدء اختبار عشوائي")
        print("3. Review missed cards / مراجعة الأخطاء")
        print("4. View missed list / عرض قائمة الأخطاء")
        print("5. Focus timer (25/5) / مؤقت التركيز")
        print("6. Exit / خروج")

        choice = input("Select an option (1-6): ").strip()
        if choice == "1":
            add_card(data)
        elif choice == "2":
            run_quiz(data, review_wrong=False)
        elif choice == "3":
            run_quiz(data, review_wrong=True)
        elif choice == "4":
            view_wrong_cards(data)
        elif choice == "5":
            pomodoro_timer()
        elif choice == "6":
            print("Good luck studying! / بالتوفيق في المذاكرة!")
            break
        else:
            print("Invalid choice, try 1-6.")


if __name__ == "__main__":
    main()
