from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(data, filename="SOC_Report.pdf"):
    styles = getSampleStyleSheet()
    users = ', '.join(data['suspicious_users']) or 'None'
    lines = [
        f"Total Events: {data['total_events']}",
        f"Successful Logins: {data['successful_logins']}",
        f"Failed Logins: {data['failed_logins']}",
        f"Suspicious Users: {users}",
        "Recommendation: Enable MFA, review user accounts",
    ]
    content = [Paragraph("SOC SECURITY REPORT", styles['Title']), Spacer(1, 12)]
    content += [Paragraph(line, styles['Normal']) for line in lines]
    SimpleDocTemplate(filename).build(content)
