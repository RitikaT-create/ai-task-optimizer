def recommend_task(emotion):
    
    mapping = {
        "happy": ["Creative Work", "Team Collaboration"],
        "sad": ["Light Tasks", "Reading", "Break"],
        "angry": ["Low Interaction Tasks", "Exercise"],
        "neutral": ["Routine Work", "Emails"],
        "fear": ["Simple Tasks"],
        "surprise": ["Exploratory Tasks"]
    }
    
    return mapping.get(emotion.lower(), ["General Tasks"])