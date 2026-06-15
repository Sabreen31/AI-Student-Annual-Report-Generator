from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(name, grade, attendance):
    pdf = SimpleDocTemplate(f"{name}_report.pdf")

    styles = getSampleStyleSheet()

    content = [
        Paragraph("Annual Student Report", styles['Title']),
        Paragraph(f"Student Name: {name}", styles['Normal']),
        Paragraph(f"Attendance: {attendance}%", styles['Normal']),
        Paragraph(f"Grade: {grade}", styles['Normal'])
    ]

    pdf.build(content)
    

print("PDF created successfully!")