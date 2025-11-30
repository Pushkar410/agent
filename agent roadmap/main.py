# main.py
import os
from google.adk.agents import (
    Agent, SequentialAgent, LoopAgent, ParallelAgent
)
from google.adk.tools import (
    BuiltinTool, PreloadMemoryTool
)
from google.adk.sessions import (
    Session, MemoryBank
)

# --- 1. IMPORT SUB-AGENTS AND TOOLS ---
from agents.roadmap_generator import RoadmapGeneratorAgent
from agents.playlist_curator import PlaylistCuratorAgent
from agents.project_planner import ProjectPlannerAgent
from tools.docx_tool import DocxGeneratorTool 
from tools.youtube_mcp import YouTubeMCPTool 

# --- 2. TOOL & MEMORY SETUP (Long Term Memory, Context Engineering) ---
memory_bank = MemoryBank(os.environ.get("GEMINI_MEMORY_BANK_ID", "local_learning_memory"))
preload_memory_tool = PreloadMemoryTool(memory_bank=memory_bank)
google_search_tool = BuiltinTool('google_search')

# --- 3. AGENT DEFINITIONS ---

# 3.1. Sub-Agents
roadmap_agent = RoadmapGeneratorAgent(tools=[google_search_tool])
playlist_agent = PlaylistCuratorAgent(tools=[YouTubeMCPTool])
project_agent = ProjectPlannerAgent()

# The Review Agent (The LLM Agent that controls the Loop)
review_agent = Agent(
    name="ReviewAgent",
    model="gemini-2.5-flash",
    instruction=(
        "You are the critical reviewer. Analyze the 'roadmap_draft' in the session state. "
        "If it is complete, set session.state['review_status'] = 'COMPLETE'. "
        "If deficient, set session.state['review_status'] = 'IN_PROGRESS' "
        "and return concise, actionable feedback (Context Compaction)."
    ),
)

# The Finalization Agent (Uses Custom DOCX Tool and Memory Bank)
finalization_agent = Agent(
    name="FinalizationAgent",
    model="gemini-2.5-flash",
    instruction=(
        "Synthesize the final roadmap, links, and projects into a single Markdown document. "
        "Then, use the 'docx_generator' tool to create the downloadable file. "
        "Finally, use the Memory Bank tool to save the core learning objectives and the final roadmap for long-term retrieval."
    ),
    tools=[DocxGeneratorTool, memory_bank]
)

# --- 4. WORKFLOW DEFINITIONS ---

def is_roadmap_complete(session: Session) -> bool:
    """Termination condition for the Loop Agent."""
    return session.state.get('review_status') == 'COMPLETE'

# A. Phase 1: Roadmap Generation (Loop Agent)
roadmap_loop = LoopAgent(
    name="RoadmapRefinementLoop",
    agent_executor=SequentialAgent(
        name="RefinementSteps",
        agents=[roadmap_agent, review_agent]
    ),
    condition=is_roadmap_complete
)

# B. Phase 2: Resource and Project Curation (Parallel Agent)
resource_curation = ParallelAgent(
    name="ResourceCuratorParallel",
    agents=[playlist_agent, project_agent]
)

# C. Root Orchestrator (REQUIRED FOR 'adk web')
# This SequentialAgent defines the full workflow structure.
root_agent = SequentialAgent(
    name="LearningWorkflowCommander",
    description="A multi-agent system for generating comprehensive, verified learning roadmaps with resources and project plans.",
    agents=[
        Agent(name="PreloadMemory", tools=[preload_memory_tool]), # Long Term Memory Retrieval
        roadmap_loop,                                            # Loop Workflow
        resource_curation,                                       # Parallel Workflow
        finalization_agent                                       # Finalization & Persistence
    ]
)