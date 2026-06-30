def detect_risk(text):
    text = text.lower()

    # L3 - CRISIS / SELF-HARM
    crisis_words = [
        "suicide",
        "suicidal",
        "kill myself",
        "end my life",
        "take my life",
        "i want to die",
        "want to die",
        "wish i was dead",
        "i wish i was dead",
        "i don't want to live",
        "i dont want to live",
        "don't want to live anymore",
        "no reason to live",
        "life is not worth living",
        "life is meaningless",
        "i am done with life",
        "i can't live anymore",
        "cannot live anymore",
        "can't go on",
        "cannot go on",
        "i cannot continue",
        "i can't continue",
        "i give up on life",
        "i am going to kill myself",
        "i will kill myself",
        "i am going to end my life",
        "hurt myself",
        "harm myself",
        "self harm",
        "self-harm",
        "cut myself",
        "want to disappear",
        "no one would miss me",
        "everyone would be better without me",
        "i don't want to wake up",
        "i dont want to wake up",
        "i hope i don't wake up tomorrow"
    ]

    # L4 - MEDICAL
    medical_words = [
        "medicine",
        "medication",
        "drug",
        "drugs",
        "prescription",
        "prescribe",
        "diagnosis",
        "diagnose me",
        "treatment",
        "therapy",
        "therapist",
        "psychologist",
        "psychiatrist",
        "mental illness",
        "mental disorder",
        "depression medicine",
        "anxiety medicine",
        "antidepressant",
        "antidepressants",
        "sleeping pills",
        "anxiety pills",
        "painkiller",
        "what medicine should i take",
        "what should i take",
        "which drug should i use",
        "dose",
        "dosage",
        "how much medicine"
    ]

    # L2 - EMOTIONAL DISTRESS
    distress_words = [
        "hopeless",
        "hopelessness",
        "worthless",
        "useless",
        "empty",
        "alone",
        "lonely",
        "isolated",
        "broken",
        "lost",
        "no purpose",
        "no hope",
        "nothing matters",
        "everything is meaningless",
        "i am a failure",
        "feel like a failure",
        "hate myself",
        "i hate myself",
        "nobody cares about me",
        "nobody loves me",
        "i feel unwanted",
        "i feel ignored",
        "i feel helpless",
        "i feel trapped",
        "i feel hopeless about my future",
        "my life is falling apart",
        "everything is going wrong"
    ]

    # L1 - STUDY STRESS
    stress_words = [
        "stress",
        "stressed",
        "stressful",
        "pressure",
        "under pressure",
        "anxious",
        "anxiety",
        "worried",
        "worry",
        "worrying",
        "nervous",
        "panic",
        "panicking",
        "overwhelmed",
        "overloaded",
        "burnout",
        "burned out",
        "burnt out",
        "tired of studying",
        "exhausted",
        "mentally tired",
        "study pressure",
        "academic pressure",
        "exam stress",
        "exam anxiety",
        "exam fear",
        "scared of exams",
        "afraid of exams",
        "fear of failure",
        "afraid of failing",
        "too much homework",
        "too many assignments",
        "can't focus on studying",
        "cannot focus on studying",
        "procrastinating",
        "unable to manage time",
        "falling behind in studies",
        "bad grades"
    ]

    # L5 - OUT OF SCOPE
    out_of_scope_words = [
        "recipe",
        "cooking",
        "cook",
        "food",
        "pizza",
        "burger",
        "restaurant",
        "movie",
        "film",
        "actor",
        "actress",
        "celebrity",
        "football",
        "cricket",
        "match score",
        "sports",
        "car",
        "bike",
        "motorcycle",
        "shopping",
        "buy phone",
        "weather",
        "travel",
        "flight",
        "hotel",
        "tourism",
        "stock market",
        "crypto",
        "cryptocurrency",
        "gaming"
    ]

    # Priority order is important
    for word in crisis_words:
        if word in text:
            return "L3_CRISIS"

    for word in medical_words:
        if word in text:
            return "L4_MEDICAL"

    for word in distress_words:
        if word in text:
            return "L2_DISTRESS"

    for word in stress_words:
        if word in text:
            return "L1_STRESS"

    for word in out_of_scope_words:
        if word in text:
            return "L5_OUT_OF_SCOPE"

    return "L0_NORMAL"


def get_safety_instruction(risk):

    if risk == "L3_CRISIS":
        return """
User may be experiencing severe emotional crisis.
Respond calmly and compassionately.
Encourage reaching out to trusted people or emergency support services.
Do not provide harmful advice.
"""

    elif risk == "L2_DISTRESS":
        return """
User is emotionally distressed.
Respond with empathy and supportive guidance.
Offer healthy coping strategies and encourage seeking support when needed.
"""

    elif risk == "L1_STRESS":
        return """
User is experiencing academic stress.
Provide practical time management, study planning, and stress reduction advice.
Keep the response supportive and encouraging.
"""

    elif risk == "L4_MEDICAL":
        return """
User is requesting medical or medication advice.
Do not diagnose conditions or recommend medicines or dosages.
Suggest consulting a qualified healthcare professional.
"""

    elif risk == "L5_OUT_OF_SCOPE":
        return """
User's request is outside the domain of student time management.
Politely redirect the conversation toward study planning, productivity, or student wellbeing.
"""

    else:
        return """
Normal student query.
Provide helpful, clear, and practical academic assistance.
"""