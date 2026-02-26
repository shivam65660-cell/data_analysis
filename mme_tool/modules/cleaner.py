import pandas as pd


def clean_data(df):
    issues = []

    # -------------------------------
    # 1️⃣ Clean Column Names
    # -------------------------------
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "_")
        .str.lower()
    )

    # -------------------------------
    # 2️⃣ Standard Column Mapping
    # (Handle different naming styles)
    # -------------------------------
    column_mapping = {
        "state_name": "state",
        "state": "state",
        "class": "class",
        "grade": "class",
        "childid": "child_id",
        "child_id": "child_id",
        "student_id": "child_id",
        "attendance_%": "attendance",
        "attendance": "attendance",
        "baseline_score": "baseline",
        "baseline": "baseline",
        "endline4_score": "endline4",
        "endline_4": "endline4",
        "endline4": "endline4",
    }

    df.rename(columns=column_mapping, inplace=True)

    # -------------------------------
    # 3️⃣ Validate Required Columns
    # -------------------------------
    required_columns = ["state", "baseline", "endline4"]

    for col in required_columns:
        if col not in df.columns:
            issues.append(f"Missing required column: {col}")

    # -------------------------------
    # 4️⃣ Missing Values Check
    # -------------------------------
    missing = df.isnull().sum()
    for col, val in missing.items():
        if val > 0:
            issues.append(f"{col} has {val} missing values")

    # -------------------------------
    # 5️⃣ Invalid Age Check
    # -------------------------------
    if "age" in df.columns:
        invalid_age = df[(df["age"] < 3) | (df["age"] > 18)]
        if not invalid_age.empty:
            issues.append(f"{len(invalid_age)} invalid age values detected")

    # -------------------------------
    # 6️⃣ Duplicate ID Check
    # -------------------------------
    if "child_id" in df.columns:
        dup = df[df.duplicated("child_id")]
        if not dup.empty:
            issues.append(f"{len(dup)} duplicate child IDs found")

    df = df.drop_duplicates()

    # -------------------------------
    # 7️⃣ Data Type Corrections
    # -------------------------------
    numeric_cols = ["baseline", "endline4", "attendance"]

    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    return df, issues
