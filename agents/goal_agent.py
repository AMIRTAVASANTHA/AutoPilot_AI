from utils.config import generate_response
def understand_goal(user_request):
    prompt = f"""
    You are the Goal Understanding Agent of AutoPilot AI.
    Your responsibility is to understand college event
    and activity requests.
    Analyse the following user request:
    {user_request}
    Identify:
    1. Main Goal
    2. Event Description
    3. Expected Participants
    4. Important Requirements
    5. Expected Outcome
    Instructions:
    - Be clear and specific.
    - Do not invent missing information.
    - Mention information as not specified if unavailable.
    - Use simple language.
    Return the result in a structured format.
    """
    try:
        response = generate_response(prompt)
        return response
    except Exception as error:
        return f"Goal Understanding Agent Error: {error}"
if __name__ == "__main__":
    sample_request = """
    Organize a technical symposium for 200 students.
    We need registration, publicity, venue arrangements,
    certificates and a technical team.
    """
    print("\n===== AUTOPILOT AI =====")
    print("\nGOAL UNDERSTANDING AGENT")
    print("\nAnalysing college request...\n")
    result = understand_goal(sample_request)
    print(result)
