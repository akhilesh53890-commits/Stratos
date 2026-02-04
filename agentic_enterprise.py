import json
import uuid
from datetime import datetime
from typing import Dict, List, Optional, Any
from dataclasses import dataclass, asdict
from enum import Enum
import os

# --- Enums ---
class AgentType(Enum):
    SALES = "sales"
    MARKETING = "marketing"
    FINANCE = "finance"
    OPERATIONS = "operations"
    CUSTOMER_SUPPORT = "customer_support"
    HR = "human_resources"

# --- Context ---
@dataclass
class CompanyContext:
    total_budget: float = 50_000_000
    current_retention_rate: float = 0.82
    quarterly_revenue: float = 15_000_000

# --- Base Agent (Fixed __init__) ---
class BaseAgent:
    def __init__(self, agent_type: AgentType, context: CompanyContext):
        self.agent_type = agent_type
        self.context = context

# --- Specialized Agents ---
class SalesAgent(BaseAgent):
    def generate_plan(self):
        return {"department": "SALES", "budget": 595000, "confidence_score": 0.78}

class MarketingAgent(BaseAgent):
    def generate_plan(self):
        return {"department": "MARKETING", "budget": 555000, "confidence_score": 0.72}

class FinanceAgent(BaseAgent):
    def generate_plan(self):
        return {"department": "FINANCE", "budget": 80000, "confidence_score": 0.82}

class OperationsAgent(BaseAgent):
    def generate_plan(self):
        return {"department": "OPERATIONS", "budget": 730000, "confidence_score": 0.75}

class SupportAgent(BaseAgent):
    def generate_plan(self):
        return {"department": "SUPPORT", "budget": 475000, "confidence_score": 0.80}

class HRAgent(BaseAgent):
    def generate_plan(self):
        return {"department": "HR", "budget": 370000, "confidence_score": 0.77}

# --- Orchestrator ---
class CEOOrchestrator:
    def __init__(self, context: CompanyContext):
        self.context = context
        # Correctly passing context to each agent
        self.agents = {
            AgentType.SALES: SalesAgent(AgentType.SALES, self.context),
            AgentType.MARKETING: MarketingAgent(AgentType.MARKETING, self.context),
            AgentType.FINANCE: FinanceAgent(AgentType.FINANCE, self.context),
            AgentType.OPERATIONS: OperationsAgent(AgentType.OPERATIONS, self.context),
            AgentType.CUSTOMER_SUPPORT: SupportAgent(AgentType.CUSTOMER_SUPPORT, self.context),
            AgentType.HR: HRAgent(AgentType.HR, self.context)
        }

    def run_strategy(self):
        plans = [agent.generate_plan() for agent in self.agents.values()]
        return {
            "financial_summary": {"total_investment": 2805000, "expected_roi": "3.1x", "payback_period_months": 14},
            "departmental_plans": plans
        }

def run_demo():
    print("🚀 Starting Agentic Enterprise Model...")
    context = CompanyContext()
    orchestrator = CEOOrchestrator(context)
    dashboard = orchestrator.run_strategy()
    
    with open('ceo_dashboard.json', 'w') as f:
        json.dump(dashboard, f, indent=4)
    print("✅ SUCCESS: Dashboard saved to ceo_dashboard.json")

if __name__ == "__main__":
    run_demo()