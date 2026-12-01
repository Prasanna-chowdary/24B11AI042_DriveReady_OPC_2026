import uuid

from langchain_core.messages import HumanMessage, AIMessage
from langgraph.types import Command

from graph import graph


def main():
    print("CareerPilot AI — Day 7")
    print("Ask about careers, skills, internships, resumes, interviews or internship complaints.")
    print("Type 'quit' to exit.\n")

    config = {"configurable": {"thread_id": str(uuid.uuid4())}}
    history = []

    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"quit", "exit"}:
            print("CareerPilot: All the best with your career journey!")
            break
        if not question:
            continue

        try:
            result = graph.invoke(
                {"question": question, "history": history},
                config=config
            )

            if "__interrupt__" in result:
                complaint = result["__interrupt__"][0].value["complaint"]
                print("\nExtracted internship complaint:")
                for key, value in complaint.items():
                    print(f"- {key.replace('_', ' ').title()}: {value}")
                decision = input("Save these details locally? (yes/no): ").strip()
                result = graph.invoke(Command(resume=decision), config=config)

            answer = result.get("answer", "I could not prepare an answer. Please try again.")
            print("\nCareerPilot:", answer)
            history.extend([
                HumanMessage(content=question),
                AIMessage(content=answer)
            ])
        except Exception as error:
            print("\nCareerPilot: Something went wrong. Check your API key and try again.")
            print("Technical detail:", error)


if __name__ == "__main__":
    main()
