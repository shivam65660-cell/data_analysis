from fpdf import FPDF

def create_pdf(summary, insights, charts):
    pdf = FPDF()
    pdf.add_page()

    pdf.set_font("Arial", size=14)
    pdf.cell(200,10,"MME Analysis Report", ln=True)

    pdf.set_font("Arial", size=11)

    pdf.cell(200,10,"State Summary", ln=True)
    for _, row in summary.iterrows():
        pdf.cell(200,8,str(dict(row)), ln=True)

    pdf.cell(200,10,"Insights", ln=True)
    for i in insights:
        pdf.cell(200,8,i, ln=True)

    for chart in charts:
        pdf.add_page()
        pdf.image(chart, x=10, y=20, w=180)

    path = "report.pdf"
    pdf.output(path)
    return path
