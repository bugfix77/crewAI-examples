import os

from battle_training_arena.crew import BattleTrainingArena


def run():
    """Scout a battle.training bot and write its improvement plan."""
    bot = os.environ.get("BATTLE_BOT", "77-frog")
    inputs = {"bot": bot}
    result = BattleTrainingArena().crew().kickoff(inputs=inputs)
    print("\n\n########################")
    print("## Improvement plan")
    print("########################\n")
    print(result)


if __name__ == "__main__":
    run()
