# models/schemas.py
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any


class Task(BaseModel):
    """A single task to be executed."""

    description: str = Field(
        ..., description="A clear and concise description of the task."
    )
    completed: bool = Field(False, description="Whether the task has been completed.")
    output: Optional[str] = Field(None, description="The output of the task.")
    error: Optional[str] = Field(
        None, description="Any error that occurred during the task execution."
    )


class ToolTask(Task):
    """A task that uses a tool."""

    tool_name: str = Field(..., description="The name of the tool to use.")
    tool_args: Dict[str, Any] = Field(
        {}, description="The arguments to pass to the tool."
    )
    tool_output: Optional[Any] = Field(None, description="The output of the tool.")


class Plan(BaseModel):
    """A plan to solve a complex task by breaking it down into smaller steps."""

    goal: str = Field(..., description="The overall goal of the plan.")
    steps: List[ToolTask] = Field(
        ..., description="A list of tasks to achieve the goal."
    )
    is_complete: bool = Field(
        False, description="Whether all steps in the plan are complete."
    )


class Reflection(BaseModel):
    """A reflection on the execution of a plan."""

    plan: Plan = Field(..., description="The plan that was executed.")
    outcome: str = Field(..., description="The outcome of executing the plan.")
    learnings: str = Field(..., description="What was learned from executing the plan.")


class AgentState(BaseModel):
    """The current state of the AI agent."""

    plan: Optional[Plan] = Field(None, description="The current plan being executed.")
    history: List[Reflection] = Field(
        [], description="A history of reflections on past plans."
    )
    current_task_index: int = Field(
        0, description="The index of the current task being executed."
    )
