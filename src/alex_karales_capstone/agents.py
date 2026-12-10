"""Two specialized LangChain agent graphs sharing the Groq provider."""
from .prompts import RESEARCH_PROMPT, REPORT_PROMPT
from .tools import build_research_tool


def create_research_agent(model):
    from langchain.agents import create_agent

    return create_agent(model=model, tools=[build_research_tool()],
                        system_prompt=RESEARCH_PROMPT)


def create_report_agent(model):
    from langchain.agents import create_agent

    # With no tools, this graph is effectively a specialized model step.
    return create_agent(model=model, tools=[], system_prompt=REPORT_PROMPT)


# TODO(learner): implement specialist competitor and leadership agents or
# equivalent research steps. Add source verification before report generation.
