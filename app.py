import io

import matplotlib.pyplot as plt
import streamlit as st

from report_generator import generate_pdf
from soc_analysis import load_logs, analyze_logs

st.title("🛡️ SOC Monitoring Dashboard")

file = st.file_uploader("Upload Log CSV", type=["csv"])

if file:
    df = load_logs(file)
    result = analyze_logs(df)

    st.subheader("📊 Summary Report")
    st.write(result)

    fig, ax = plt.subplots()
    ax.pie([result['successful_logins'], result['failed_logins']],
           labels=['Successful', 'Failed'], autopct='%1.1f%%')
    st.pyplot(fig)

    st.subheader("👤 User Activity")
    st.bar_chart(df['username'].value_counts())

    st.subheader("🚨 Suspicious Users")
    st.write(result['suspicious_users'] or "None detected")

    pdf = io.BytesIO()
    generate_pdf(result, pdf)
    st.download_button("Download PDF", pdf.getvalue(), "SOC_Report.pdf", "application/pdf")
