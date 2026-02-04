import matplotlib.pyplot as plt
import seaborn as sns
import json
import os

def generate_visuals():
    if not os.path.exists('ceo_dashboard.json'):
        print("❌ Error: ceo_dashboard.json not found! Run agentic_enterprise.py first.")
        return

    with open('ceo_dashboard.json', 'r') as f:
        data = json.load(f)

    # This line checks for multiple possible names to avoid the KeyError
    plans = data.get('departmental_plans') or data.get('plans') or data.get('execution_plans')
    
    if not plans:
        print(f"❌ Error: Could not find plan data. Available keys: {list(data.keys())}")
        return

    # Create the figure
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10))
    sns.set_theme(style="whitegrid")

    depts = [p.get('department', 'N/A') for p in plans]
    budgets = [p.get('budget', 0) for p in plans]
    scores = [p.get('confidence_score', 0) * 100 for p in plans]

    # Plot 1: Budget Allocation
    sns.barplot(x=depts, y=budgets, palette='viridis', ax=ax1)
    ax1.set_title('Strategic Budget Allocation by Department', fontsize=16)
    
    # Plot 2: Confidence Levels
    sns.lineplot(x=depts, y=scores, marker='o', color='red', ax=ax2)
    ax2.set_title('Agent Execution Confidence (%)', fontsize=16)
    ax2.set_ylim(0, 100)

    plt.tight_layout()
    plt.savefig('agentic_enterprise_dashboard.png')
    print("✅ Success! agentic_enterprise_dashboard.png has been created.")

if __name__ == "__main__":
    generate_visuals()