def estimate_time(task):
    t = task.lower()
    if "study programming" in t or "learn-ai" in t:
        return 90
    if "english learning" in t or "workout" in t:
        return 30
    if "project" in t or "jop preparation" in t :
        return 90
    if "exam preparation" in t:
        return 45
    return 60
