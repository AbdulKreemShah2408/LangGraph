# LangGraph Exploration & Agent Workflows

This repository serves as a structured log of my journey mastering LangGraph. It documents my progression from understanding foundational graph mechanics to building production-ready multi-agent systems, advanced RAG pipelines, and interactive human-in-the-loop workflows.

---

## Core Concepts Mastered

*   **Foundations & ReAct Design:** Building basic execution graphs and state-driven ReAct agents.
*   **Self-Correction Loops:** Implementing reflection and advanced reflexion mechanisms to iteratively refine LLM outputs.
*   **Type-Safe Schemas:** Enforcing structured outputs using Pydantic data validation within the graph state.
*   **Advanced State Management:** Deep diving into message persistence, memory handling, and state manipulation across nodes.
*   **Interactive Systems:** Designing conversational chatbots equipped with tool access and state checkpointers.
*   **Human-in-the-Loop Integration:** Embedding manual approval steps, execution interrupts, and resume configurations.
*   **Intelligent Retrieval:** Architecting RAG agents capable of query classification and iterative reasoning.
*   **Complex Architectures:** Orchestrating multi-agent systems utilizing supervisor routing and modular subgraphs.
*   **Real-time Mechanics:** Streaming runtime events and debugging step-by-step graph execution.

---

## Directory Navigation

*   `1_Introduction/` & `1_introduction/` — Initial steps with LangGraph fundamentals and ReAct patterns.
*   `2_basic_reflection_system/` — A foundational generate-and-critique loop.
*   `2_reflection_agent/` — Practical implementation of localized reflection nodes.
*   `3_structured_outputs/` — Managing typed graph transitions using Pydantic schemas.
*   `4_reflexion_agent_system/` — An advanced, tool-aware actor-critic revision loop.
*   `5_state_deepdive/` — Under the hood of state compilation, message tracks, and data flow.
*   `6_react_agent/` — Constructing a fully custom ReAct agent using raw graph nodes.
*   `7_chatbot/` — Building conversational interfaces backed by toolsets and persistence layers.
*   `8_human-in-the-loop/` — Setting up breakpoints for human verification and state overwrites.
*   `9_RAG_agent/` — Developing cognitive routing and retrieval strategies within a graph.
*   `10_multi_agent_architecture/` — Designing hierarchal multi-agent networks and nested subgraphs.
*   `11_streaming/` — Handling token streams and monitoring live node transitions.
*   `First_project_RAG/` — A self-contained, end-to-end RAG application with supporting assets.

---

## Getting Started

1. Set up and activate a clean Python virtual environment (`venv` or `conda`).
2. Install all required packages via:
```bash
   pip install -r requirements.txt