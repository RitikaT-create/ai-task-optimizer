stress_states = ["sad", "angry", "fear"]

def check_stress(emotion):
    if emotion.lower() in stress_states:
        return True
    return False

def send_alert(employee_name, emotion):
    print(f"⚠ ALERT: {employee_name} may be stressed ({emotion})")