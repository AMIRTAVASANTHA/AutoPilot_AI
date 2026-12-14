
import streamlit as st
from workflow.graph import run_autopilot

st.set_page_config(
    page_title="AutoPilot AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AutoPilot AI")
st.subheader("Autonomous Multi-Agent College Workflow Automation")

st.write(
    "Enter your college event requirements. "
    "AutoPilot AI will plan, prioritize, assign and monitor tasks."
)

user_request = st.text_area(
    "Enter your college event request:",
    placeholder="Example: Organize a technical symposium for 200 students..."
)

if st.button("Generate Workflow", type="primary"):

    if not user_request.strip():
        st.warning("Please enter your event requirements.")

    else:
        with st.spinner("Five AI agents are working..."):

            try:
                result = run_autopilot(user_request)

                st.success("Workflow generated successfully!")

                st.header("1. Goal Understanding Report")
                st.markdown(result["goal_report"])

                st.header("2. Task Planning Report")
                st.markdown(result["task_plan"])

                st.header("3. Priority Report")
                st.markdown(result["priorities"])

                st.header("4. Team Assignment Report")
                st.markdown(result["assignments"])

                st.header("5. Execution & Monitoring Report")
                st.markdown(result["monitoring_report"])

            except Exception as error:
                st.error(f"Workflow Error: {error}")
