import streamlit as st
import json
import os
import matplotlib.pyplot as plt
import seaborn as sns
from agentic_enterprise import CEOOrchestrator, CompanyContext

# Web App Config
st.set_page_config(page_title="AgentX Dashboard", layout="wide")

st.title("🚀 Agentic Enterprise Operating Model")
ceo_prompt = st.text_input("Enter Strategic Goal:", "Improve quarterly retention by 8% without increasing CAC")

if st.button("Generate Enterprise Plan"):
    # 1. Logic Execution
    context = CompanyContext()
    orchestrator = CEOOrchestrator(context)
    dashboard = orchestrator.run_strategy()

    # 2. Metrics
    col1, col2, col3 = st.columns(3)
    col1.metric("Investment", f"${dashboard['financial_summary']['total_investment']:,}")
    col2.metric("ROI", dashboard['financial_summary']['expected_roi'])
    col3.metric("Payback", f"{dashboard['financial_summary']['payback_period_months']} Mo")

    # 3. Visualization
    st.header("Strategic Visualizations")
    fig, ax = plt.subplots(figsize=(10, 5))
    plans = dashboard['departmental_plans']
    depts = [p['department'] for p in plans]
    budgets = [p['budget'] for p in plans]
    sns.barplot(x=depts, y=budgets, palette='viridis', ax=ax)
    st.pyplot(fig)
    st.success("Plan Generated!")