from flask import Flask, render_template, request, send_file
import pandas as pd
import os

from mme_tool.config import UPLOAD_FOLDER
from mme_tool.modules.cleaner import clean_data
from mme_tool.modules.charts import save_chart
from mme_tool.modules.insights import generate_insights
from mme_tool.modules.report import create_pdf
from mme_tool.modules.analyzer import (
    state_summary,
    learning_improvement,
    priority_schools,
    attendance_analysis
)

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Ensure upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    file = request.files["file"]
    path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(path)

    # ----------------------------
    # 1️⃣ Detect Sheets
    # ----------------------------
    xls = pd.ExcelFile(path)
    print("Available Sheets:", xls.sheet_names)

    # Use first sheet by default
    sheet_name = xls.sheet_names[0]

    # ----------------------------
    # 2️⃣ Auto-detect Header Row
    # ----------------------------
    df = None

    for i in range(15):  # check first 15 rows
        temp = pd.read_excel(path, sheet_name=sheet_name, header=i)
        temp.columns = temp.columns.str.strip()

        if any("State" in str(col) for col in temp.columns):
            df = temp
            print(f"Header detected at row: {i}")
            break

    # Fallback: use first sheet normally
    if df is None:
        df = pd.read_excel(path, sheet_name=sheet_name)
        print("No header auto-detected, using default header.")

    # ----------------------------
    # 3️⃣ Clean Data
    # ----------------------------
    df, issues = clean_data(df)

    print("COLUMNS AFTER CLEANING:")
    print(df.columns.tolist())

    # If state column missing, create default
    if "state" not in df.columns:
        print("State column missing — adding default.")
        df["state"] = sheet_name.split("_")[0]

    # ----------------------------
    # 4️⃣ Analysis
    # ----------------------------
    summary = state_summary(df)
    grade, state, best_grade, best_state = learning_improvement(df)
    priority = priority_schools(df)
    attendance, corr = attendance_analysis(df)

    # ----------------------------
    # 5️⃣ Charts
    # ----------------------------
    chart1 = save_chart(grade, "class", "improvement", "grade.png")
    chart2 = save_chart(state, "state", "improvement", "state.png")

    # ----------------------------
    # 6️⃣ Insights
    # ----------------------------
    insights = generate_insights(best_grade, best_state, corr)

    # ----------------------------
    # 7️⃣ PDF
    # ----------------------------
    pdf = create_pdf(summary, insights, [chart1, chart2])

    return render_template(
        "result.html",
        issues=issues,
        insights=insights,
        pdf=pdf
    )


@app.route("/download/<path:filename>")
def download(filename):
    return send_file(filename, as_attachment=True)


if __name__ == "__main__":
    app.run(debug=True)
