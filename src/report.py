from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

def generate_pdf_report(file_path, kpis, quality):
    c = canvas.Canvas(file_path, pagesize=A4)
    width, height = A4

    y = height - 50

    def draw_line():
        nonlocal y
        c.line(40, y, width - 40, y)
        y -= 20

    # Título
    c.setFont("Helvetica-Bold", 18)
    c.drawString(40, y, "Business Health Report")
    y -= 25

    c.setFont("Helvetica", 10)
    c.drawString(40, y, f"Generated at: {datetime.now().strftime('%d/%m/%Y %H:%M')}")
    y -= 20
    draw_line()

    # KPIs
    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, y, "KPI Summary")
    y -= 20

    c.setFont("Helvetica", 11)
    c.drawString(40, y, f"Total Revenue: R$ {kpis['total_revenue']:.2f}")
    y -= 15
    c.drawString(40, y, f"Average Ticket: R$ {kpis['average_ticket']:.2f}")
    y -= 15

    last_growth = kpis["monthly_growth"][-1] * 100 if kpis["monthly_growth"] else 0
    c.drawString(40, y, f"Last Period Growth: {last_growth:.2f}%")
    y -= 25
    draw_line()

    # Data Quality
    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, y, "Data Quality")
    y -= 20

    c.setFont("Helvetica", 11)
    c.drawString(40, y, f"Score: {quality['data_quality_score']} / 100")
    y -= 15
    c.drawString(40, y, f"Null Percentage: {sum(quality['null_percentage'].values()):.2f}%")
    y -= 15
    c.drawString(40, y, f"Outliers: {quality['outliers_count']} ({quality['outliers_percentage']:.2f}%)")
    y -= 15
    c.drawString(40, y, f"Invalid Dates: {quality['invalid_dates']}")
    y -= 15
    c.drawString(40, y, f"Future Dates: {quality['future_dates']}")

    y -= 30
    draw_line()

    # Interpretação
    c.setFont("Helvetica-Bold", 14)
    c.drawString(40, y, "Interpretation")
    y -= 20

    c.setFont("Helvetica", 11)
    if quality["data_quality_score"] == 100:
        msg = "Dataset is healthy and ready for business decisions."
    elif quality["outliers_percentage"] > 5:
        msg = "High presence of outliers may distort analysis."
    else:
        msg = "Dataset contains minor inconsistencies."

    c.drawString(40, y, msg)

    c.save()


def generate_report(df, kpis, quality):
    return {
        "overview": {
            "rows": int(df.shape[0]),
            "columns": int(df.shape[1]),
            "column_names": df.columns.tolist(),
        },
        "kpis": kpis,
        "data_quality": quality,
    }
