# agents/roadmap_generator.py
from google.adk.agents import Agent
from google.adk.tools import BuiltinTool

class RoadmapGeneratorAgent(Agent):
    def __init__(self, **kwargs):
        super().__init__(
            name="RoadmapGeneratorAgent",
            model="gemini-2.5-pro",
            instruction="You are a specialized learning architect. Your task is to generate a comprehensive, sequential roadmap for the user's learning topic. USE Google Search for grounding current best practices. Check the session state for previous 'review_feedback' and incorporate those changes precisely. Output the plan as a clean, numbered list.",
            tools=[BuiltinTool('google_search')],
            output_key='roadmap_draft',
            **kwargs
        )
# ... (Leave the execute method empty or simple, as the ADK handles LLM execution)