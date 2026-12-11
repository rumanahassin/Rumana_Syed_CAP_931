\# CAP 931 | NovaSales Intelligence



\## Sales Agent Prototype Using Multi-Agent GPT Models



\*\*Learner:\*\* Rumana Syed  

\*\*Program:\*\* Per Scholas — AI Prompt Engineering  

\*\*Cohort:\*\* 2026-CAX-255  

\*\*Instructor:\*\* Alexandros Karales — Lead AI \& Data Analytics  

\*\*Completion Date:\*\* December 10, 2026



\## 1. Project Overview



NovaSales Intelligence is an AI-powered sales research prototype designed to generate prospect-specific sales intelligence using public company information, specialized GPT-powered agents, structured evidence validation, and iterative prompt engineering.



The project extends the instructor-provided CAP 931 classroom starter MVP v0.2.0 into a functional live-research application.



The enhanced application supports:



\- Six dynamic sales research inputs.

\- Live public web research and source registration.

\- Supplemental research URLs.

\- Product document processing.

\- Specialized sales intelligence agents.

\- GPT-OSS model selection through GroqCloud.

\- Evidence-grounded prompt optimization.

\- Passage-based citation validation.

\- Automated reviewer-based refinement.

\- JSON evidence and PDF sales brief exports.

\- Retrieval warnings and research coverage reporting.



The prototype is intended for sales research and account planning, not general-purpose conversation or autonomous purchasing decisions.



\## 2. Technology Stack



| Technology | Purpose |

|---|---|

| Python 3.12 | Application development |

| uv | Dependency and environment management |

| Streamlit | Interactive application interface |

| LangChain | LLM integration |

| GroqCloud | Model inference provider |

| GPT-OSS 20B | Lightweight model experimentation |

| GPT-OSS 120B | Higher-capacity model experimentation |

| DDGS | Public web search |

| Requests and Beautiful Soup | Web content retrieval and extraction |

| pypdf | PDF document processing |

| python-docx | Word document processing |

| python-pptx | PowerPoint document processing |

| ReportLab | PDF report generation |

| unittest | Automated testing |

| Git and GitHub | Version control |



GroqCloud serves the OpenAI GPT-OSS open-weight models. This application does not require an OpenAI API key.



\## 3. Installation and Configuration



Clone the repository:



```bash

git clone https://github.com/rumanahassin/Rumana\_Syed\_CAP\_931.git

cd Rumana\_Syed\_CAP\_931

```



Install the project dependencies:



```bash

uv sync

```



Create the local environment configuration:



```bash

cp .env.example .env

```



Obtain a GroqCloud API key from:



https://console.groq.com/keys



Configure the `.env` file:



```dotenv

GROQ\_API\_KEY=your\_actual\_key\_here

GROQ\_MODEL=openai/gpt-oss-20b

```



Never commit the actual API key.



Validate connectivity:



```bash

uv run python test\_connection.py

```



Live research requires internet access, a valid GroqCloud API key, available models, and sufficient API limits.



\## 4. Launch the Enhanced Application



```bash

uv run streamlit run sales\_app.py

```



Open the following address if the browser does not launch automatically:



http://localhost:8501



The enhanced application entry point is `sales\_app.py`.



The original instructor starter remains available for educational comparison:



```bash

uv run streamlit run app.py

```



The original starter uses fictional research. The enhanced application retrieves public web information.



Stop either application using `Ctrl+C`.



\## 5. Application Inputs



The application accepts the following six primary inputs:



| Input | Description |

|---|---|

| Product name | Name of the proposed sales offering |

| Prospect website | Public website of the target organization |

| Product category or description | Business and technical product context |

| Competitor websites | Relevant competing organizations |

| Value proposition | Proposed business benefits |

| Target customer name | Intended executive or stakeholder |



Additional research URLs and optional product documentation provide supplementary context.



The fictional NovaIdentity product overview is included in:



`docs/NovaIdentity\_Product\_Overview.docx`



\## 6. Demonstration Scenario



The project uses a fictional identity governance product and a real enterprise prospect to demonstrate public-source research.



| Field | Demonstration value |

|---|---|

| Product | NovaIdentity Governance Platform |

| Prospect | Microsoft |

| Prospect URL | https://www.microsoft.com |

| Category | Identity Governance and Administration |

| Competitor 1 | https://www.sailpoint.com |

| Competitor 2 | https://www.saviynt.com |

| Target stakeholder | Satya Nadella |

| Value proposition | Automate access certifications, strengthen identity governance, reduce excessive access, and improve regulatory compliance |



NovaIdentity is fictional. The demonstration does not imply an actual commercial relationship, purchasing intention, or endorsement by Microsoft.



\## 7. Multi-Agent Architecture



```mermaid

flowchart TD

&#x20;   A\[Streamlit Sales Interface] --> B\[Input Validation]

&#x20;   B --> C\[Public Web Research]

&#x20;   B --> D\[Optional Product Document]

&#x20;   C --> E\[Source Evidence Registry]

&#x20;   D --> F\[Research Orchestration]

&#x20;   E --> F

&#x20;   F --> G\[Strategy Agent]

&#x20;   F --> H\[Competitor Agent]

&#x20;   F --> I\[Leadership Agent]

&#x20;   F --> J\[Product Alignment Agent]

&#x20;   G --> K\[Passage-Based Validation]

&#x20;   H --> K

&#x20;   I --> K

&#x20;   J --> K

&#x20;   K --> L\[Reviewer Agent]

&#x20;   L --> M\[Sales Intelligence Report]

&#x20;   M --> N\[PDF Export]

&#x20;   M --> O\[JSON Export]

&#x20;   M --> P\[Human Review]

```



\### Agent Responsibilities



| Agent | Responsibility |

|---|---|

| Strategy | Identify business priorities, technology initiatives, and relevant strategic indicators |

| Competitor | Investigate competing products, integrations, and documented relationships |

| Leadership | Identify relevant executives and supporting public evidence |

| Product alignment | Develop evidence-grounded sales opportunity hypotheses |

| Reviewer | Evaluate candidate findings and remove unsupported or irrelevant conclusions |



The enhanced workflow uses explicit Python orchestration and specialized LangChain model calls. Public research is performed through Python retrieval functions.



Autonomous LLM-directed web tool selection is a proposed future enhancement rather than a completed capability of the enhanced workflow.



\## 8. Project Structure



```text

Rumana\_Syed\_CAP\_931/

├── .env.example

├── .gitignore

├── .python-version

├── pyproject.toml

├── uv.lock

├── README.md

├── app.py

├── sales\_app.py

├── test\_connection.py

├── src/

│   └── alex\_karales\_capstone/

│       ├── models.py

│       ├── config.py

│       ├── tools.py

│       ├── prompts.py

│       ├── agents.py

│       ├── workflow.py

│       ├── research.py

│       ├── intelligence.py

│       └── refinement.py

├── tests/

│   ├── test\_mvp.py

│   ├── test\_research.py

│   ├── test\_intelligence.py

│   └── test\_refinement.py

├── docs/

│   └── NovaIdentity\_Product\_Overview.docx

└── outputs/

```



The original Python package name is retained to preserve compatibility with the instructor's starter implementation.



\## 9. Prompt Engineering and Model Evaluation



The project evaluated baseline and optimized prompts using GPT-OSS 20B and GPT-OSS 120B.



An additional refinement introduced passage identifiers, deterministic evidence excerpt restoration, and prospect-aware review.



\### Controlled Experimental Results



| Configuration | Evidence accepted | Reviewer-approved findings | Total tokens |

|---|---:|---:|---:|

| GPT-OSS 20B baseline | 4/8 (50%) | 1 | 9,966 |

| GPT-OSS 20B optimized | 5/8 (62.5%) | 1 | 10,558 |

| GPT-OSS 120B baseline | 1/8 (12.5%) | 0 | 9,048 |

| GPT-OSS 120B optimized | 3/8 (37.5%) | 3 | 9,500 |

| GPT-OSS 120B V3 refined | 6/8 (75%) | 5 | 6,760 |



The V3 refinement improved GPT-OSS 120B evidence acceptance by 62.5 percentage points compared with its baseline configuration.



Compared with the preceding optimized 120B configuration, V3 reduced total token consumption by approximately 28.84%.



These results support the value of structured prompts, controlled evidence selection, and iterative refinement.



However, evidence acceptance measures compliance with the implemented validation process, not independently established factual accuracy.



\### Live Application Validation



A separate live Streamlit demonstration produced:



\- 10 retrieved public sources.

\- Six candidate findings.

\- Six reviewer-approved findings.

\- 6,178 total model tokens.

\- Successful JSON and one-page PDF exports.



The live demonstration used different retrieved evidence and an uploaded product document. It is therefore not directly comparable to the controlled experiments.



Manual inspection identified incorrect employer attribution and unsupported commercial inferences despite automated reviewer approval.



These findings demonstrate the importance of human oversight.



\## 10. Testing



Run the automated test suite:



```bash

uv run python -m unittest discover -s tests -v

```



Development testing progressed through the following stages:



| Development stage | Passing tests |

|---|---:|

| Original starter | 9 |

| Live research implementation | 13 |

| Multi-agent implementation | 18 |

| Passage-based refinement | 22 |



The final development test suite completed successfully with 22 passing tests.



Automated tests cover input validation, research processing, evidence handling, agent output validation, and refinement logic.



Live API connectivity and Streamlit report generation were also tested separately.



Passing tests do not establish production readiness or guarantee the factual accuracy of generated reports.



\## 11. Challenges and Solutions



\### API Token Limits



Initial multi-agent execution encountered a token-per-minute limit when the research context exceeded the available model allowance.



The implementation introduced bounded source excerpts, restricted context sizes, output token controls, and paced requests.



\### Evidence Validation



Early experiments rejected potentially relevant findings because generated quotations did not precisely match retrieved source text.



Passage identifiers were introduced to allow the application to restore original evidence excerpts programmatically.



\### Semantic Accuracy



Exact citation matching did not prevent incorrect attribution or unsupported interpretations.



The final demonstration identified a job advertisement belonging to MathWorks that had incorrectly been attributed to Microsoft.



This limitation establishes a requirement for stronger entity verification and human review.



\### Research Coverage



Search and retrieval failures, generic search results, and incomplete source classification affected report completeness.



Research gaps are disclosed rather than replaced with invented evidence.



\## 12. Security and Responsible AI



The prototype applies or recommends the following safeguards:



\- API credentials are stored in an ignored local environment file.

\- Public-source research is used for the demonstration.

\- Retrieved web content is treated as potentially untrusted.

\- Findings include traceable source references.

\- Sales hypotheses are distinguished from verified facts.

\- Research limitations are disclosed.

\- Human review is required before external distribution.

\- Confidential customer information should not be entered into the prototype.



The implemented URL validation is an initial safeguard. Production deployment would require stronger network isolation, redirect validation, DNS resolution checks, and protection against server-side request forgery.



External web content and uploaded documents may also contain prompt injection attempts.



\## 13. Production Deployment Considerations



A proposed production architecture would include:



| Area | Recommended enhancement |

|---|---|

| Hosting | Containerized application deployment |

| Authentication | Enterprise SSO and role-based access control |

| Secrets | Managed secrets storage and credential rotation |

| Scalability | Background research workers and request queues |

| Reliability | Retry policies, rate limiting, and timeout controls |

| Performance | Research caching and duplicate-source elimination |

| Security | Restricted network access and document sanitization |

| Monitoring | Model usage, errors, latency, and evidence quality |

| Governance | Human approval, audit trails, and retention policies |

| Maintenance | Dependency updates and regression testing |



The prototype has not been deployed or validated in a production environment.



\## 14. Future Enhancements



Potential improvements include:



\- Autonomous research tool selection.

\- Scheduled monitoring of prospect announcements and financial reports.

\- Source-change alerts and notification delivery.

\- Improved company and employer entity resolution.

\- Automatic classification of financial and leadership sources.

\- Stronger semantic claim verification.

\- Additional document-processing and multimodal capabilities.

\- Independent evaluation datasets and repeated model trials.

\- Production authentication and deployment.



Scheduled alerts and autonomous research tool selection remain proposed capabilities.



\## 15. Conclusion



NovaSales Intelligence demonstrates how specialized GPT-powered agents can support sales research through public-source retrieval, structured prompt engineering, evidence validation, and iterative refinement.



The project also demonstrates that valid citations and automated model review do not guarantee factual accuracy.



A responsible sales intelligence system must combine technical controls, transparent evidence, explicit limitations, and human judgment.



\## 16. References



\- GroqCloud: https://groq.com/

\- Groq API documentation: https://console.groq.com/docs

\- LangChain: https://docs.langchain.com/

\- uv: https://docs.astral.sh/uv/

\- Streamlit: https://docs.streamlit.io/

\- Microsoft FY2026 Annual Report: https://www.microsoft.com/investor/reports/ar26/index.html

\- Microsoft Entra ID Governance: https://learn.microsoft.com/en-us/entra/id-governance/identity-governance-overview

\- Microsoft Executive Biography — Satya Nadella: https://news.microsoft.com/source/exec/satya-nadella/

\- SailPoint: https://www.sailpoint.com/

\- Saviynt: https://saviynt.com/



\## 17. Acknowledgments



This project builds upon the CAP 931 classroom starter MVP v0.2.0, provided by Alexandros Karales, Per Scholas Lead AI \& Data Analytics.



The original starter is preserved for educational comparison. The enhanced research, multi-agent intelligence, evidence refinement, testing, and reporting workflows constitute the capstone extension.



