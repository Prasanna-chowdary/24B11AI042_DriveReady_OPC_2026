# Day 6 – CareerPilot AI using LangGraph

## Project Overview
CareerPilot AI is an AI-powered career guidance assistant designed to help college students with career planning, skill development, internships, resume improvement, interview preparation, and complaints.

## Technologies Used
- Python
- LangChain
- LangGraph
- Groq API
- Google Colab

## Features
- **Career Guidance:** Suggests suitable career paths and job roles.
- **Skill Guidance:** Recommends skills and beginner-friendly learning paths.
- **Internship Guidance:** Provides internship preparation and application guidance.
- **Resume Assistance:** Helps improve resume sections and project descriptions.
- **Interview Preparation:** Supports interview practice and mock interviews.
- **Complaint Assistance:** Helps students draft internship-related and placement-related complaints.

## Workflow
1. Student enters a query.
2. The system identifies the query category.
3. LangGraph routes the query to the appropriate agent.
4. The selected agent generates a response using the Groq LLM.
5. The response is displayed to the student.

## How to Run
1. Open the notebook in Google Colab.
2. Add your Groq API key in Colab Secrets.
3. Run all cells in order.
4. Enter a student query.
5. Get career guidance from CareerPilot AI.

## Learning Outcome
Learned how to build a workflow using LangGraph, classify user queries, create multiple AI agents, and route queries to the appropriate agents.

## Note
CareerPilot AI does not access a live internship database or officially submit complaints.
