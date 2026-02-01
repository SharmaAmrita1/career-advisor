def analyze_text(user_text):
    text = user_text.lower()

    scores = {
        "Software Developer": 0,
        "Data Analyst": 0,
        "Web Developer": 0,
        "Cyber Security": 0,
        "AI Engineer": 0
    }

    keywords = {
        "Software Developer": ["coding", "programming", "c", "java", "python"],
        "Data Analyst": ["data", "sql", "analysis", "statistics"],
        "Web Developer": ["html", "css", "javascript", "web"],
        "Cyber Security": ["security", "network", "hacking"],
        "AI Engineer": ["ai", "machine learning", "ml", "data"]
    }

    for career in keywords:
        for word in keywords[career]:
            if word in text:
                scores[career] += 1

    return scores
