from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Flashcard-Quiz Backend")

# ================== CORS ==================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ================== HEALTH CHECK ==================

@app.get("/health")
def health_check():
    return {
        "status": "OK",
        "message": "Backend connected successfully"
    }

# ================== FLASHCARD DATA ==================

flashcard_data = {
    "Animals": [
        "🐶", "🐱", "🐼", "🐯", "🦁",
        "🐸", "🐵", "🐷", "🐮", "🐔"
    ],
    "Birds": [
        "🐦", "🦅", "🦉", "🦜", "🐧",
        "🦆", "🕊️", "🦢", "🦩", "🐓"
    ],
    "Instruments": [
        "🎸", "🎹", "🥁", "🎻", "🎺",
        "🎷", "🪕", "🪗", "🎼", "🪘"
    ]
}

# ================== FLASHCARD APIs ==================

@app.get("/flashcards/categories")
def get_flashcard_categories():
    return {
        "categories": list(flashcard_data.keys())
    }

@app.get("/flashcards/{category}")
def get_flashcards_by_category(category: str):
    if category not in flashcard_data:
        return {"error": "Category not found"}

    return {
        "category": category,
        "cards": flashcard_data[category]
    }

@app.post("/flashcards/submit")
def submit_flashcard_result(payload: dict):
    won = payload.get("won", False)

    return {
        "message": "Flashcard result stored",
        "won": won
    }

# ================== QUIZ DATA ==================

quiz_data = {
    "English Grammar": [
        {
            "question": "Choose the correct sentence.",
            "options": [
                "She don’t like apples",
                "She doesn’t like apples",
                "She don’t likes apples",
                "She didn’t likes apples"
            ],
            "answer": 1
        },
        {
            "question": "Identify the noun.",
            "options": ["Run", "Quickly", "Happiness", "Blue"],
            "answer": 2
        },
        {
            "question": "Choose the correct verb form.",
            "options": [
                "He go to school",
                "He goes to school",
                "He gone to school",
                "He going school"
            ],
            "answer": 1
        },
        {
            "question": "Which is a pronoun?",
            "options": ["Apple", "Run", "She", "Happy"],
            "answer": 2
        },
        {
            "question": "Identify the adjective.",
            "options": ["Quick", "Run", "Slowly", "Think"],
            "answer": 0
        }
    ],

    "Biology": [
        {
            "question": "What is the powerhouse of the cell?",
            "options": ["Nucleus", "Ribosome", "Mitochondria", "Chloroplast"],
            "answer": 2
        },
        {
            "question": "Which organ pumps blood?",
            "options": ["Brain", "Lungs", "Heart", "Kidney"],
            "answer": 2
        },
        {
            "question": "Plants prepare food using?",
            "options": ["Respiration", "Digestion", "Photosynthesis", "Excretion"],
            "answer": 2
        },
        {
            "question": "Which gas do humans inhale?",
            "options": ["Oxygen", "Carbon dioxide", "Nitrogen", "Hydrogen"],
            "answer": 0
        },
        {
            "question": "Which part of plant makes food?",
            "options": ["Root", "Stem", "Leaf", "Flower"],
            "answer": 2
        }
    ],

    "Social Science": [
        {
            "question": "Who was the first President of India?",
            "options": [
                "Jawaharlal Nehru",
                "Dr. Rajendra Prasad",
                "Mahatma Gandhi",
                "Sardar Patel"
            ],
            "answer": 1
        },
        {
            "question": "India got independence in which year?",
            "options": ["1945", "1946", "1947", "1950"],
            "answer": 2
        },
        {
            "question": "Who is known as the Father of the Nation?",
            "options": ["Nehru", "Patel", "Gandhi", "Bose"],
            "answer": 2
        },
        {
            "question": "Capital of India?",
            "options": ["Mumbai", "Delhi", "Kolkata", "Chennai"],
            "answer": 1
        },
        {
            "question": "Which is a democratic country?",
            "options": ["India", "China", "North Korea", "None"],
            "answer": 0
        }
    ],

    "Mathematics": [
        {
            "question": "What is 12 × 8?",
            "options": ["96", "88", "108", "86"],
            "answer": 0
        },
        {
            "question": "Square root of 64?",
            "options": ["6", "7", "8", "9"],
            "answer": 2
        },
        {
            "question": "10 + 15 = ?",
            "options": ["20", "25", "30", "35"],
            "answer": 1
        },
        {
            "question": "What is 9 × 9?",
            "options": ["81", "72", "99", "90"],
            "answer": 0
        },
        {
            "question": "50 ÷ 5 = ?",
            "options": ["5", "10", "15", "20"],
            "answer": 1
        }
    ]
}

quiz_topics = list(quiz_data.keys())

# ================== QUIZ APIs ==================

@app.get("/quiz/topics")
def get_quiz_topics():
    return quiz_topics


@app.get("/quiz/{topic}")
def get_quiz_by_topic(topic: str):
    if topic not in quiz_data:
        return {"questions": []}

    return {
        "topic": topic,
        "questions": quiz_data[topic]
    }
