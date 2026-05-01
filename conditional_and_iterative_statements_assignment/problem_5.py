def validate_attendance(attendance_percentage):
    if attendance_percentage >= 90:
        result = "Excellent"
    elif 75 <= attendance_percentage <= 89:
        result = "Satisfactory"
    else:
        result = "Poor"
    print(result)
    return result

