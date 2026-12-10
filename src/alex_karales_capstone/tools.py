"""Fictional research fixture and LangChain tool registration."""


def demo_research(company_url: str) -> str:
    """Pure Python fixture; never visits a URL or invents real sources."""
    return (
        f"Requested prospect URL (not fetched): {company_url}\n"
        "FICTIONAL SCENARIO ONLY: Example Corporation is considering cloud "
        "modernization, analytics and process automation.\n"
        "Actual strategy, competitor relationships, leadership and financial "
        "filings: unverified.\n"
        "Sources: none retrieved. Do not treat this as actual prospect data."
    )


def build_research_tool():
    from langchain_core.tools import tool

    @tool
    def get_company_research(company_url: str) -> str:
        """Return fictional sample research for a supplied prospect URL. No live retrieval."""
        # TODO(learner): implement approved public data retrieval with citations.
        # Never fetch arbitrary private/internal addresses; validate redirects,
        # apply timeouts and size limits, and respect site access rules.
        return demo_research(company_url)

    return get_company_research
