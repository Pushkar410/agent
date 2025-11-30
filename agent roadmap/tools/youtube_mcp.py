# tools/youtube_mcp.py
from google.adk.tools import FunctionTool
from google.adk.sessions import ToolContext

# This represents the MCP use case (high-speed media content search)
def youtube_search(concept: str, tool_context: ToolContext) -> str:
    """
    Simulates a search for the best playlist for a given concept.
    """
    print(f"[Tool: YouTube] Searching for playlist on: '{concept}'")
    
    # Simple, deterministic mock result
    playlist_id = concept.replace(' ', '_').lower()
    url = f"https://youtube.com/playlist?list={playlist_id}_best_of"
    
    return f"Playlist found for '{concept}': {url}"

YouTubeMCPTool = FunctionTool(
    func=youtube_search,
    name='youtube_search',
    description="Searches for and returns the single best, comprehensive video playlist URL for a given learning concept. Represents the MCP capability."
)