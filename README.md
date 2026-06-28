# AI Customer Support Router (ADK 2.0)

A dynamic, multi-agent AI routing system built with Google's Agent Development Kit (ADK) 2.0 and Gemini 2.5 Flash.

## Engineering Highlights
During the development of this local AI agent, I encountered significant framework drift between the tutorial documentation and the live ADK 2.3.0 environment (specifically regarding Pydantic validation and deprecated Workflow nodes). 

To ensure stability, I re-engineered the architecture:
* **Pivoted from a multi-agent graph** to a **Single Orchestrator + Tool-based** architecture.
* Implemented strict routing functions to act as structural guardrails.
* Enabled real-time hot-reloading for rapid local development.

## The Architecture
The AI dynamically evaluates intent and triggers the appropriate local Python function based on the conversational context.

![Architecture Graph](architecture.png)

---

## Boilerplate Framework Commands

| Command              | Description                                                                                 |
| -------------------- | ------------------------------------------------------------------------------------------- |
| `agents-cli install` | Install dependencies using uv                                                               |
| `agents-cli playground` | Launch local development environment                                                                |
| `agents-cli lint`    | Run code quality checks                                                                     |
| `agents-cli eval`    | Evaluate agent behavior                                                                     |