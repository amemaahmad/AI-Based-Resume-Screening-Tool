from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
import io

def generate_pdf_resume(original_text, improvements):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    custom_style = ParagraphStyle(
        name='Custom',
        parent=styles['Normal'],
        fontSize=11,
        leading=14,
        spaceAfter=10
    )

    elements = []

    elements.append(Paragraph("📄 Original Resume", styles["Heading2"]))
    for line in original_text.split("\n"):
        elements.append(Paragraph(line.strip(), custom_style))
    elements.append(Spacer(1, 20))

    if improvements:
        elements.append(Paragraph("✨ Improvements Applied", styles["Heading2"]))
        for imp in improvements:
            elements.append(Paragraph(f"<b>{imp['section']}:</b> {imp['suggestion']}", custom_style))

    doc.build(elements)
    buffer.seek(0)
    return buffer