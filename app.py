"""Streamlit entry point. Run with: uv run streamlit run app.py"""
import streamlit as st

from alex_karales_capstone.models import SalesInputs, example_inputs
from alex_karales_capstone.workflow import run_sales_workflow

st.set_page_config(page_title="Groq Sales Assistant", page_icon="🤖", layout="wide")
st.title("AI Sales Research Assistant")
st.caption("CAP 931 • Per Scholas classroom starter • Groq + LangChain + Streamlit")
st.warning("Teaching MVP: all research is fictional. Neither mode fetches live web data.")

with st.sidebar:
    st.header("Execution mode")
    mode = st.radio("Choose a mode", ["demo", "live"], format_func=lambda m: {
        "demo": "Offline demo (no API key)", "live": "Live Groq (API charges may apply)"}[m])
    st.info("Offline mode simulates the workflow with Python. Live mode calls Groq through LangChain and uses a fictional research tool.")
    st.markdown("**Learner extensions:** live research, citations, specialist agents, report template and evaluation.")

sample = example_inputs()
with st.form("sales_form"):
    st.subheader("Account information")
    left, right = st.columns(2)
    with left:
        product_name = st.text_input("Product name", sample.product_name)
        company_url = st.text_input("Prospective company URL", sample.company_url)
        product_category = st.text_input("Product category", sample.product_category)
    with right:
        target_customer = st.text_input("Target customer", sample.target_customer)
        competitors = st.text_area("Competitor URLs (one per line)", "\n".join(sample.competitors))
        value_proposition = st.text_area("Value proposition", sample.value_proposition)
    submitted = st.form_submit_button("Generate sales report", type="primary")

if submitted:
    st.session_state.pop("result", None)
    try:
        inputs = SalesInputs.from_form(product_name, company_url, product_category,
                                       competitors, value_proposition, target_customer)
        with st.spinner("Running the sales workflow..."):
            st.session_state["result"] = run_sales_workflow(inputs, mode=mode)
    except ValueError:
        # Do not display raw provider errors, which may expose secrets.
        st.error("Check the required fields, URL format, and API configuration.")
    except Exception:
        st.error("Workflow failed. Check API key, billing, model access and network; run test_connection.py for a connection check.")

result = st.session_state.get("result")
if result is not None:
    st.divider()
    a, b, c = st.columns(3)
    a.metric("Run mode", result.mode)
    b.caption("Model")
    b.write(result.model)
    c.metric("Agent tool called", "Yes" if result.tool_called else "N/A (demo)")
    report_tab, research_tab = st.tabs(["Sales report", "Research trace"])
    with report_tab:
        st.markdown(result.report)
        st.download_button("Download report (.md)", data=result.report,
                           file_name="sales_account_report.md", mime="text/markdown")
    with research_tab:
        st.text(result.research)
        st.caption("This is the research-stage output, not a full agent execution trace.")
