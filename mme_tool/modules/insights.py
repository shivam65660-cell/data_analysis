def generate_insights(best_grade, best_state, corr):
    insights = []

    insights.append(
        f"Grade {best_grade['Class']} showed highest improvement."
    )

    insights.append(
        f"{best_state['State']} performed best overall."
    )

    if corr > 0.5:
        insights.append("Attendance strongly impacts learning.")
    else:
        insights.append("Attendance shows weak impact.")

    return insights
