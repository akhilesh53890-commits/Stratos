from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib import colors
import json
import os

def create_pdf():
    filename = "Executive_Report_Agentic_Enterprise.pdf"
    
    if not os.path.exists('ceo_dashboard.json'):
        print("❌ Error: ceo_dashboard.json not found! Run agentic_enterprise.py first.")
        return

    with open('ceo_dashboard.json', 'r') as f:
        data = json.load(f)

    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter

    # --- Title Page ---
    c.setFont("Helvetica-Bold", 28)
    c.drawCentredString(width/2, height - 100, "EXECUTIVE REPORT")
    c.setFont("Helvetica", 18)
    c.drawCentredString(width/2, height - 140, "Agentic Enterprise Operating Model")
    c.setStrokeColor(colors.blue)
    c.line(100, height - 160, width - 100, height - 160)

    # --- Summary Section ---
    # Using .get() prevents KeyErrors if a name is slightly different
    fin = data.get('financial_summary', {})
    investment = fin.get('total_investment', 0)
    roi = fin.get('expected_roi', 'N/A')
    # This line checks both common names for the payback period
    payback = fin.get('payback_period') or fin.get('payback_period_months') or 'N/A'

    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 200, "Project Summary:")
    c.setFont("Helvetica", 12)
    text = c.beginText(50, height - 230)
    text.textLine(f"Total Investment: ${investment:,}")
    text.textLine(f"Expected ROI: {roi}")
    text.textLine(f"Payback Period: {payback} months")
    c.drawText(text)

    # --- Departmental Breakdown ---
    plans = data.get('departmental_plans', [])
    y_pos = height - 320
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, y_pos, "Departmental Execution Plans:")
    
    c.setFont("Helvetica", 10)
    for plan in plans:
        y_pos -= 30
        dept = plan.get('department', 'Unknown')
        budget = plan.get('budget', 0)
        c.drawString(70, y_pos, f"• {dept}: ${budget:,}")

    c.save()
    print(f"✅ Success! Executive report PDF created: {filename}")

if __name__ == "__main__":
    create_pdf()