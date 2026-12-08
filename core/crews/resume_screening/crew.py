# Agent is the worker
# Task is what is the job we want to execute
# Crew is the team
# Process is how the team need to work
from crewai import Agent, Process, Task, Crew
# This library allows the basic decorators.
from crewai.project import CrewBase, agent, crew, task
# We need an LLM to think with the Crew
# We will build our LLM --> in tools folder - main_llm
from core.tools import basic_llm

@CrewBase
class ResumeScreeningCrew:
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"
    
    @agent
    def resume_screening_agent(self) -> Agent:
        return Agent (
            config=self.agents_config["resume_screening_agent"],
            verbose=True, # Print how the agent is thinking on the terminal.
            llm=basic_llm,
        )
        
    @task
    def resume_screening_task(self) -> Task:
        return Task(
            config=self.tasks_config["resume_screening_task"],
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )