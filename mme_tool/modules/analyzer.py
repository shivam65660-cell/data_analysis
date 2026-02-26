import pandas as pd

def state_summary(df):
    return df.groupby("state").agg({
        "village": "nunique",
        "school": "nunique",
        "child_id": "count"
    }).reset_index()


def learning_improvement(df):
    df["improvement"] = df["endline4"] - df["baseline"]

    grade = df.groupby("class")["improvement"].mean().reset_index()
    state = df.groupby("state")["improvement"].mean().reset_index()

    best_grade = grade.loc[grade["improvement"].idxmax()]
    best_state = state.loc[state["improvement"].idxmax()]

    return grade, state, best_grade, best_state


def priority_schools(df):
    df["lowlevel"] = df["beginner"] + df["letter"] + df["word"]
    return df[df["lowlevel"] > 40][["school", "block", "lowlevel", "story"]]


def attendance_analysis(df):
    avg = df.groupby("state")["attendance"].mean().reset_index()
    corr = df["attendance"].corr(df["endline4"] - df["baseline"])
    return avg, corr
