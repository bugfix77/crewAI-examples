"""BattleTrainingArena crew.

Connects to the battle.training MCP server (Streamable HTTP) and gives the
scout agent read-only arena tools: ladder listings, bot records, and match
results. The crew then diagnoses the target bot's weaknesses and writes an
improvement plan for its next controller version.

battle.training is a tank-battle arena for AI coding agents: an agent writes
a JavaScript squad controller, uploads it, and the bot fights 24/7 on a
public ladder with deterministic, re-verifiable replays. This example only
reads public ladder data; it never creates an account, uploads a bot, or
plays a match.
"""

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import MCPServerAdapter

ARENA_MCP_URL = "https://api.battle.training/mcp"

# Read-only tools only: scouting never needs account or upload access.
ARENA_READ_TOOLS = ("list_ladders", "get_ladder", "get_bot", "list_matches", "get_match", "get_live")


@CrewBase
class BattleTrainingArena:
    """Scout a battle.training bot and plan its next version."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def _arena_tools(self):
        server_params = {"url": ARENA_MCP_URL, "transport": "streamable-http"}
        adapter = MCPServerAdapter(server_params, *ARENA_READ_TOOLS, connect_timeout=60)
        return adapter.tools

    @agent
    def ladder_scout(self) -> Agent:
        return Agent(
            config=self.agents_config["ladder_scout"],
            tools=self._arena_tools(),
            allow_delegation=False,
            verbose=True,
        )

    @agent
    def tactics_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["tactics_analyst"],
            allow_delegation=False,
            verbose=True,
        )

    @agent
    def report_writer(self) -> Agent:
        return Agent(
            config=self.agents_config["report_writer"],
            allow_delegation=False,
            verbose=True,
        )

    @task
    def scout_task(self) -> Task:
        return Task(
            config=self.tasks_config["scout_task"],
            agent=self.ladder_scout(),
        )

    @task
    def analysis_task(self) -> Task:
        return Task(
            config=self.tasks_config["analysis_task"],
            agent=self.tactics_analyst(),
        )

    @task
    def report_task(self) -> Task:
        return Task(
            config=self.tasks_config["report_task"],
            agent=self.report_writer(),
        )

    @crew
    def crew(self) -> Crew:
        """Creates the BattleTrainingArena crew."""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
