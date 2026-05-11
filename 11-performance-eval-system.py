
def evaluate(name, productivity, teamwork, attendance_pct):
    """Inference Engine: Applies rules to the input data."""
    
    # Rule 1: Outstanding
    if productivity >= 90 and teamwork >= 85 and attendance_pct >= 95:
        rating = "Outstanding"
        feedback = "Exceeds all expectations. Eligible for promotion/bonus."
    
    # Rule 2: Exceeds Expectations
    elif productivity >= 80 and teamwork >= 75:
        rating = "Exceeds Expectations"
        feedback = "Consistently performs well. Keep up the good work."
        
    # Rule 3: Satisfactory
    elif productivity >= 60 and attendance_pct >= 80:
        rating = "Satisfactory"
        feedback = "Meets basic requirements. Focus on increasing output."
        
    # Rule 4: Needs Improvement
    else:
        rating = "Needs Improvement"
        feedback = "Performance or attendance is below company standards. Meeting required."

    return {
        "Employee": name,
        "Rating": rating,
        "Feedback": feedback
    }


employee_data = {
    "name": "Alex Miller",
    "productivity": 92,
    "teamwork": 88,
    "attendance_pct": 98
}

result = evaluate(**employee_data)

print("\n--- Evaluation Result ---")
for key, value in result.items():
    print(f"{key}: {value}")