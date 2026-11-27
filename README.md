# AI-Powered Student Attendance Assistant

An AI-powered student attendance assistant built using Python, Google Agent Development Kit (ADK), and Gemini.

The project helps students calculate their attendance percentage, evaluate whether they can reach a required attendance target, and calculate medically adjusted attendance based on an assumed university policy.

## Features

- **Attendance Calculator:** Calculates attendance percentages from attended and conducted classes.
- **Attendance Eligibility:** Evaluates whether a student can achieve a target percentage within a fixed semester schedule.
- **Future Class Calculator:** Determines the minimum number of remaining classes a student must attend.
- **Medical Attendance Adjustment:** Calculates adjusted attendance by excluding approved medical classes from the total class count.
- **Input Validation:** Handles invalid attendance values and class schedules.
- **AI Interaction:** Uses a Gemini-powered ADK agent to understand student queries and call Python calculation tools.

## Technologies Used

- Python
- Google Agent Development Kit (ADK)
- Google Gemini API
- Git and GitHub

## Project Structure

```text
attendance_assistant/
├── agent.py
├── attendance_tools.py
├── test_attendance.py
├── __init__.py
├── .gitignore
└── README.md
```

## Setup and Installation

1. Clone the repository:

```bash
git clone https://github.com/Srishti2411/attendance_assistant.git
```

2. Navigate into the project:

```bash
cd attendance_assistant
```

3. Create and activate a virtual environment.

4. Install Google ADK:

```bash
python -m pip install google-adk
```

5. Create a `.env` file in the project directory and add your Gemini API key:

```text
GOOGLE_API_KEY=your_api_key_here
```

Never upload your API key or `.env` file to GitHub.

6. Run the agent from the parent directory:

```bash
adk run attendance_assistant
```

## Running Tests

Run the calculation tests using:

```bash
python test_attendance.py
```

## Important Notes and Limitations

- Attendance information is provided by the user; the application does not connect to university attendance databases.
- The medical adjustment currently demonstrates an assumed policy in which approved medical classes are excluded from the total class count.
- Medical days must be converted into the corresponding number of classes before calculation.
- Actual university attendance and medical leave policies may differ. Verify the applicable rules before relying on the result.

## Future Improvements

- Add a user-friendly web interface.
- Support configurable university attendance policies.
- Improve error handling and automated testing.
- Explore attendance report generation.

## Author

**Srishti Sharma**
