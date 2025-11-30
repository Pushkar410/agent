# 📚 README.md: Learning Workflow Commander

This document details the complete architecture and deployment for the **Learning Workflow Commander**, a sophisticated multi-agent system built using the **Google Agent Development Kit (ADK)** and the Gemini LLM.

The system automates the generation of structured learning roadmaps, resource curation, project ideation, and delivers the final result as a downloadable Word document (.docx).

---

## 1. 💡 Project Flow and Feature Integration

The system operates in three sequential phases, governed by the **`root_agent` (Sequential Agent)**, utilizing every advanced ADK feature requested. 

### 1.1 Architectural Flow (Three Sequential Phases)

| Phase | Agent Type Used | Core Functionality | ADK Feature Included |
| :--- | :--- | :--- | :--- |
| **Phase 1: Refinement** | **Loop Agent** (Sequential Agents inside) | Iteratively drafts and refines the roadmap using external search and self-critique until it meets high quality. | **Loop Agents, Sequential Agents, Context Engineering** |
| **Phase 2: Curation** | **Parallel Agent** | Splits the finalized roadmap into individual concepts and simultaneously searches for resources and creates project ideas for *every* concept. | **Parallel Agents, MCP/Custom Tools** |
| **Phase 3: Finalization**| **LLM Agent** (Sequential) | Synthesizes all data, creates the final document, and ensures long-term persistence. | **Long Term Memory (Memory Bank), Custom Tools** |

### 1.2 Feature Integration Summary

| Feature | ADK Implementation Detail | Used By |
| :--- | :--- | :--- |
| **LLM Agents** | All specialty agents (`RoadmapGenerator`, `ReviewAgent`, etc.) | Defined in `agents/` |
| **Built-in Tool** | `BuiltinTool('google_search')` | `RoadmapGeneratorAgent` |
| **MCP Use Case Tool** | `YouTubeMCPTool` (designed for high-speed media content search). | `PlaylistCuratorAgent` |
| **Custom Tool** | `DocxGeneratorTool` (uses `python-docx` for file creation). | `FinalizationAgent` |
| **Long Term Memory**| **`MemoryBank`** used by the `PreloadMemoryTool` (read) and the `FinalizationAgent` (write). | `main.py` |
| **Context Engineering**| **`ReviewAgent`** generates concise, compacted feedback for the next loop iteration. | `ReviewAgent` logic |
| **Long-Running Ops** | Enabled by running on the ADK runtime, allowing the process to pause/resume for potential human intervention. | ADK Runtime |

---

## 2. 🏗️ Workflow Diagram

The following Mermaid syntax represents the flow of the **Sequential**, **Loop**, and **Parallel** agents in the system.

```mermaid
graph TD
    subgraph Root_Agent[SequentialAgent: LearningWorkflowCommander]
        A[1. PreloadMemoryTool (Read Long Term Memory)] --> B;
        B(Phase 1: Roadmap Refinement) --> C;
        C(Phase 2: Resource Curation) --> D;
        D[4. FinalizationAgent (DOCX + Save to MemoryBank)] --> E[Workflow Complete];
    end

    subgraph Loop[LoopAgent: RoadmapRefinementLoop]
        B --> F{Review Status = IN_PROGRESS?};
        F -- Yes --> G[RoadmapGeneratorAgent (LLM + Google Search)];
        G --> H[ReviewAgent (LLM + Context Compaction)];
        H --> F;
        F -- No --> C;
    end

    subgraph Parallel[ParallelAgent: ResourceCuratorParallel]
        C --> J1(PlaylistCuratorAgent [MCP Tool]);
        C --> J2(ProjectPlannerAgent);
        J1 & J2 --> C_End[Collect Results];
    end