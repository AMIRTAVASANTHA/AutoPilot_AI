from utils.config import generate_response
def create_task_plan(goal_report):
    prompt = f"""
    You are the Task Planning Agent of AutoPilot AI.
    Your responsibility is to convert college event
    requirements into actionable tasks.
    Here is the Goal Understanding Report:
    {goal_report}
    Create a detailed task plan.
    For each task include:
    1. Task ID
    2. Task Name
    3. Task Description
    4. Required Resources
    5. Dependencies
    Rules:
    - Create practical tasks.
    - Do not invent unavailable information.
    - Organize tasks logically.
    - Mention missing information clearly.
    Return the result in a structured format.
    """
    try:
        response = generate_response(prompt)
        return response
    except Exception as error:
        return f"Task Planning Agent Error: {error}"
if __name__ == "__main__":
    sample_goal = """
    Main Goal: Organize a technical symposium.
    Participants: 200 students.
    Requirements:
    - Registration
    - Publicity
    - Venue arrangements
    - Certificates
    - Technical team
    """
    print("\n===== AUTOPILOT AI =====")
    print("\nTASK PLANNING AGENT")
    print("\nGenerating task plan...\n")
    result = create_task_plan(sample_goal)
    print(result)
