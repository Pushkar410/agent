# agents/playlist_curator.py
from google.adk.agents import Agent

class PlaylistCuratorAgent(Agent):
    def __init__(self, tools, **kwargs):
        super().__init__(
            name="PlaylistCuratorAgent",
            model="gemini-2.5-flash", 
            instruction="You are a rapid resource curator. Use the 'youtube_search' tool to find the single best, most comprehensive video playlist link for the provided learning concept. Output ONLY the concept name and the best link.",
            tools=tools,
            **kwargs
        )