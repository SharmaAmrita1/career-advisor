def behavior_score(clicked_career):
    scores = {
        "Software Developer": 0,
        "Data Analyst": 0,
        "Web Developer": 0,
        "Cyber Security": 0,
        "AI Engineer": 0
    }

    if clicked_career in scores:
        scores[clicked_career] += 2

    return scores
