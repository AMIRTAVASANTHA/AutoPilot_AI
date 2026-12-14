
from agents.goal_agent import understand_goal
from agents.planning_agent import create_task_plan
from agents.priority_agent import prioritize_tasks
from agents.assignment_agent import assign_tasks
from agents.monitoring_agent import monitor_tasks


def run_autopilot(user_request):

    print("\n[Agent 1] Understanding the goal...")
    goal_report = understand_goal(user_request)

    print("\n[Agent 2] Creating the task plan...")
    task_plan = create_task_plan(goal_report)

    print("\n[Agent 3] Analysing task priorities...")
    priorities = prioritize_tasks(task_plan)

    print("\n[Agent 4] Assigning tasks to teams...")
    assignments = assign_tasks(task_plan)

    print("\n[Agent 5] Monitoring tasks...")
    monitoring_report = monitor_tasks(
        task_plan,
        assignments
    )

    return {
        "goal_report": goal_report,
        "task_plan": task_plan,
        "priorities": priorities,
        "assignments": assignments,
        "monitoring_report": monitoring_report
    }
