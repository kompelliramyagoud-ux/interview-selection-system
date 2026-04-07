from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(name, score, probability):

    doc = SimpleDocTemplate("report.pdf")
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph(f"Candidate: {name}", styles['Normal']))
    elements.append(Paragraph(f"Match Score: {score}%", styles['Normal']))
    elements.append(Paragraph(f"Probability: {probability}%", styles['Normal']))

    doc.build(elements)