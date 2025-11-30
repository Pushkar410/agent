# agents/project_planner.py
from google.adk.agents import Agent

class ProjectPlannerAgent(Agent):
    def __init__(self, **kwargs):
        super().__init__(
            name="ProjectPlannerAgent",
            model="gemini-2.5-flash",
            instruction="You are a project ideation expert. Generate ONE high-impact project idea related to the given concept. Then, break down that project into a sequential 5-step basic build guide (Plan, Setup, Core Feature, Advanced Feature, Deploy). Output the idea and the 5 steps.",
            **kwargs
        )