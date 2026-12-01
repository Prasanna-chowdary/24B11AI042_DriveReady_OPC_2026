from typing import Literal
from typing_extensions import TypedDict

from pydantic import BaseModel, Field
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_core.output_parsers import StrOutputParser
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt

from tools import create_llm, save_complaint

llm = create_llm()

SYSTEM = """You are CareerPilot AI, a friendly Career & Internship Guidance Assistant for college students.
Help students explore career paths, build skills and learning roadmaps, prepare for internships,
improve resumes, practise interviews, and understand internship-related concerns.
Give practical, honest, beginner-friendly, step-by-step guidance.
Never guarantee placements or jobs. Do not invent live vacancies, deadlines, stipends or company policies.
Never ask for passwords, OTPs or sensitive identity information."""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM),
    MessagesPlaceholder(variable_name="history"),
    ("human", "{question}")
])
career_chain = prompt | llm | StrOutputParser()


class Complaint(BaseModel):
    organization: str = Field(description="College or company name, or Unknown")
    issue: str = Field(description="Short description of the internship-related issue")
    date_or_period: str = Field(description="Relevant date or period, or Not provided")
    requested_help: str = Field(description="What help the student is requesting")


class CareerState(TypedDict, total=False):
    question: str
    intent: str
    history: list
    answer: str
    complaint: dict
    approved: bool


def classify(state: CareerState):
    categories = ["career", "skills", "internship", "resume", "interview", "complaint", "other"]
    result = llm.invoke(
        "Classify this student message into exactly one category: "
        + ", ".join(categories)
        + ". Return only the category word.\nMessage: "
        + state["question"]
    ).content.strip().lower()
    if result not in categories:
        result = "other"
    return {"intent": result}


def guidance(state: CareerState):
    answer = career_chain.invoke({
        "question": state["question"],
        "history": state.get("history", [])
    })
    return {"answer": answer}


def extract(state: CareerState):
    details = llm.with_structured_output(Complaint).invoke(state["question"])
    return {"complaint": details.model_dump()}


def approval(state: CareerState):
    decision = interrupt({
        "question": "Review the extracted complaint. Save it locally?",
        "complaint": state["complaint"]
    })
    return {"approved": str(decision).strip().lower() in ("yes", "y")}


def save(state: CareerState):
    save_complaint(state["complaint"])
    return {"answer": "Your complaint details were saved locally. No message was sent to the organization."}


def decline(state: CareerState):
    return {"answer": "No complaint details were saved."}


def route_intent(state: CareerState) -> Literal["extract", "guidance"]:
    return "extract" if state["intent"] == "complaint" else "guidance"


def route_approval(state: CareerState) -> Literal["save", "decline"]:
    return "save" if state.get("approved") else "decline"


builder = StateGraph(CareerState)
builder.add_node("classify", classify)
builder.add_node("guidance", guidance)
builder.add_node("extract", extract)
builder.add_node("approval", approval)
builder.add_node("save", save)
builder.add_node("decline", decline)
builder.add_edge(START, "classify")
builder.add_conditional_edges("classify", route_intent, {
    "extract": "extract",
    "guidance": "guidance"
})
builder.add_edge("guidance", END)
builder.add_edge("extract", "approval")
builder.add_conditional_edges("approval", route_approval, {
    "save": "save",
    "decline": "decline"
})
builder.add_edge("save", END)
builder.add_edge("decline", END)

graph = builder.compile(checkpointer=InMemorySaver())
