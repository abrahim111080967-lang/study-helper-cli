# Study Helper CLI

A lightweight, zero-dependency Python command-line tool for managing flashcards, taking random quizzes, tracking missed questions, and running a 25/5 focus timer. Supports both English and Arabic input.

## Features
- Add and save flashcards (question & answer) organized by subject in a local `flashcards.json` file.
- Run shuffled quizzes for all subjects or a single selected subject with score percentage.
- Automatically track missed questions in a separate review list and clear them once answered correctly during review.
- Built-in focus timer (25 min study / 5 min break / custom duration).

## Requirements
- Python 3.6 or higher (uses only standard libraries: `json`, `os`, `random`, `time`).

## How to Run
```bash
python study_helper.py
```

## Roadmap
- Import flashcards from CSV files.
- Save daily study statistics.

## بالعربي
أداة بسيطة ببايثون تشتغل من سطر الأوامر بدون أي مكتبات خارجية، تساعدك في حفظ بطاقات المذاكرة (سؤال وجواب) حسب المادة، وإجراء اختبارات عشوائية، ومراجعة الأسئلة اللي أخطأت فيها تلقائياً، مع مؤقت تركيز (25 دقيقة مذاكرة و5 دقائق راحة).

للتشغيل:
```bash
python study_helper.py
```

## License
MIT License

