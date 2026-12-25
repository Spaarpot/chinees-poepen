def make_rounds(max_cards):
    """Create the round sequence: count up, play max twice, count down."""
    rounds = list(range(1, max_cards + 1))
    rounds.append(max_cards)
    rounds.extend(range(max_cards - 1, 0, -1))
    return rounds


def get_number(prompt, maximum):
    """Ask for a whole number between 0 and maximum."""
    while True:
        value = input(prompt)
        try:
            number = int(value)
            if 0 <= number <= maximum:
                return number
        except ValueError:
            pass
        print(f"Enter a whole number from 0 to {maximum}.")


def get_player_entries(players, cards, entry_type):
    """Collect entries and enforce the total rule for this stage."""
    while True:
        values = []
        print(f"\nEnter {entry_type} (0 to {cards})")
        for player in players:
            values.append(get_number(f"{player['name']}: ", cards))

        total = sum(values)
        if entry_type == "predicted tricks" and total == cards:
            print(
                f"The total of all predictions cannot equal {cards}. "
                "Please enter them again."
            )
        elif entry_type == "achieved tricks" and total > cards:
            print(
                f"The total of all achieved tricks cannot be more than {cards}. "
                "Please enter them again."
            )
        else:
            return values


def main():
    print("=== CHINEES POEPEN SCOREKEEPER ===")

    while True:
        try:
            player_count = int(input("Number of players (minimum 2): "))
            if player_count >= 2:
                break
        except ValueError:
            pass
        print("Please enter a whole number of at least 2.")

    players = []
    for i in range(player_count):
        name = input(f"Name of player {i + 1}: ").strip()
        while not name or any(p["name"].lower() == name.lower() for p in players):
            print("Name cannot be empty or duplicate.")
            name = input(f"Name of player {i + 1}: ").strip()
        players.append({"name": name, "score": 0})

    while True:
        try:
            max_cards = int(input("Maximum number of cards (1-52): "))
            if 1 <= max_cards <= 52:
                break
        except ValueError:
            pass
        print("Please enter a whole number between 1 and 52.")

    rounds = make_rounds(max_cards)
    history = []

    print("\nRound sequence:", " - ".join(str(cards) for cards in rounds))

    for round_number, cards in enumerate(rounds, start=1):
        print("\n" + "=" * 40)
        print(f"ROUND {round_number}/{len(rounds)} — {cards} card(s)")
        print("=" * 40)

        predictions = get_player_entries(players, cards, "predicted tricks")
        achieved = get_player_entries(players, cards, "achieved tricks")

        round_results = []
        for i, player in enumerate(players):
            bid = predictions[i]
            got = achieved[i]
            if bid == got:
                points = 10 + 2 * got
            else:
                points = -2 * abs(bid - got)

            player["score"] += points
            round_results.append({
                "name": player["name"],
                "predicted": bid,
                "achieved": got,
                "points": points,
            })

        history.append({"round": round_number, "cards": cards, "players": round_results})

        print("\nRound results:")
        for result in round_results:
            sign = "+" if result["points"] > 0 else ""
            print(
                f"{result['name']}: predicted {result['predicted']}, "
                f"achieved {result['achieved']}, {sign}{result['points']} points"
            )

        print("\nLeaderboard:")
        for rank, player in enumerate(
            sorted(players, key=lambda p: p["score"], reverse=True), start=1
        ):
            print(f"{rank}. {player['name']}: {player['score']} points")

    highest_score = max(player["score"] for player in players)
    winners = [player["name"] for player in players if player["score"] == highest_score]

    print("\n" + "=" * 40)
    print("GAME FINISHED!")
    if len(winners) == 1:
        print(f"Winner: {winners[0]} with {highest_score} points!")
    else:
        print(f"It's a tie between {', '.join(winners)} with {highest_score} points!")

    print("\nFinal leaderboard:")
    for rank, player in enumerate(
        sorted(players, key=lambda p: p["score"], reverse=True), start=1
    ):
        print(f"{rank}. {player['name']}: {player['score']} points")


if __name__ == "__main__":
    main()
