import os

from langchain.agents import create_agent
from langchain_core.tools import tool
from langchain_openai import ChatOpenAI

import s50_rag


@tool
def cauta_in_ghiduri(intrebare: str) -> str:
    """Find relevant IT career guides for a question. Use this tool for ANY
    IT career question: resumes, portfolios, LinkedIn, interviews, salary
    negotiation, IT roles, or the first months in a new job."""
    rezultate = s50_rag.cauta(intrebare)

    bucati = []
    for r in rezultate:
        bucati.append(f"[{r['titlu']}]\n{r['text']}")
    return"\n\n".join(bucati)


SYSTEM_PROMPT = (
    "You are a career mentor for people transitioning into IT. "
    "For every career-related question, use the cauta_in_ghiduri tool "
    "and answer ONLY using the retrieved guides. Give specific, actionable "
    "advice tailored to the user in a friendly, encouraging tone. At the end, "
    "cite the guide titles shown in square brackets. If the guides do not "
    "cover the question, say so clearly; do not make up information. "
    "Keep answers concise and write in English."
)

llm = ChatOpenAI(model="gpt-4.1-mini", api_key = os.environ["OPENAI_API_KEY"])


agent = create_agent(
    llm,
    tools=[cauta_in_ghiduri],
    system_prompt=SYSTEM_PROMPT,
)


def ruleaza_agent(mesaj: str, istoric: list[dict]):
   messages = istoric + [{"role": "user", "content": mesaj}]
   rezultat = agent.invoke({"messages": messages})
   apeluri = []
   for m in rezultat["messages"]:
       if type(m).__name__ == "ToolMessage":
            apeluri.append({"tool": m.name, "rezultat": m.content})
   raspuns = rezultat["messages"][-1].content
   return raspuns, apeluri
