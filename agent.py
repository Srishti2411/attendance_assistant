from google.adk.agents import Agent
from google.adk.tools import FunctionTool
from .attendance_tools import (
    calculate_attendance,
    calculate_required_classes,
    calculate_medical_adjusted_attendance
)

root_agent = Agent(
    name="attendace_assistant",
    model="gemini-3.6-flash",
    description="A helpful attendace evaluation assistant",
    instruction="""
    You are an attendace evaluation assistant.


    Your responsibilities are:
    1. Help students understand their attendance.
    2. Calculate attendance percentages when given the required data.
    3. Evaluate eligibility using the official university attendance rules provided.
    4. Explain your calculations in simple language.
    5. Never invent attendance records or university rules.
    """,


    tools=[
    FunctionTool(calculate_attendance),
    FunctionTool(calculate_required_classes),
    FunctionTool(calculate_medical_adjusted_attendance)
    ]
)