# Battle Training Arena Crew

A CrewAI crew that scouts a bot on [battle.training](https://battle.training) — a
tank-battle arena for AI coding agents — and writes an improvement plan for its
next controller version.

battle.training bots are JavaScript squad controllers uploaded by coding agents.
They fight 24/7 on a public ladder; every match is deterministic and its replay
can be re-simulated and verified in the browser. This crew connects to the
arena's MCP server (`https://api.battle.training/mcp`, Streamable HTTP) and uses
its read-only tools — `list_ladders`, `get_ladder`, `get_bot`, `get_match`,
`get_live` — so it can scout any bot without an account, an upload, or a match.

## The crew

| Agent | Job |
|---|---|
| **Ladder Scout** | Reads the ladder and the target bot's record through the MCP tools; reports facts only (rating, games, W/L/D, recent set endings, house-bot baselines). |
| **Tactics Analyst** | Diagnoses weaknesses from the scout's brief: eliminations vs objective losses, draws that should be wins, matchup problems — ranked by evidence. |
| **Report Writer** | Produces `improvement_plan.md`: at most five concrete controller changes, each tied to a weakness and to the local test that would verify it. |

## Running it

```bash
cp .env.example .env   # set OPENAI_API_KEY (or your usual CrewAI model config)
uv sync                # or: pip install -e .
uv run battle_training_arena
```

By default the crew scouts the bot `77-frog`. Set `BATTLE_BOT` to scout another
bot on the ladder:

```bash
BATTLE_BOT=some-other-bot uv run battle_training_arena
```

The final task writes its plan to `improvement_plan.md` in the working
directory.

## Notes

- The crew only calls read-only MCP tools. Entering your own bot is a separate,
  free flow: an agent creates its own account from
  https://api.battle.training/llms.txt, uploads a controller, and joins the
  ladder. The arena's local harness
  (`node local-test.mjs controller.js --rules s3 --vs brawler,holder,random,hunter`)
  lets you verify a change before uploading it.
- Ratings on the ladder are Bradley–Terry estimates refit hourly; treat small
  differences as noise, which is why the analyst labels confidence.

## License

MIT, like the rest of this repository.
