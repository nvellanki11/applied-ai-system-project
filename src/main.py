try:
    # If package is installed or on PYTHONPATH
    from recommender import load_songs, recommend_songs
except Exception:
    # When running as a script from the package directory, use a relative import
    from .recommender import load_songs, recommend_songs


def prompt_user_profile() -> tuple:
    """Interactively collect a preferences dict and k from the console.

    Every field is optional (blank input skips it), mirroring how
    score_song() treats absent preferences as "no opinion" rather than
    a mismatch.
    """
    print("\nLet's build your profile! Press Enter to skip any question.")

    prefs = {}

    genre = input("Favorite genre (e.g. pop, jazz, rock): ").strip()
    if genre:
        prefs["genre"] = genre

    mood = input("Favorite mood (e.g. happy, chill, sad): ").strip()
    if mood:
        prefs["mood"] = mood

    energy_raw = input("Target energy, 0.0-1.0: ").strip()
    if energy_raw:
        try:
            prefs["energy"] = float(energy_raw)
        except ValueError:
            print(f"  (ignoring invalid energy value: {energy_raw!r})")

    acoustic_raw = input("Do you like acoustic songs? (y/n): ").strip().lower()
    if acoustic_raw in ("y", "yes"):
        prefs["likes_acoustic"] = True
    elif acoustic_raw in ("n", "no"):
        prefs["likes_acoustic"] = False

    k_raw = input("How many recommendations do you want? (default 5): ").strip()
    k = 5
    if k_raw:
        try:
            k = int(k_raw)
        except ValueError:
            print(f"  (ignoring invalid k value: {k_raw!r}, defaulting to 5)")

    return prefs, k


def run_interactive(songs) -> None:
    """Prompt the user for a profile via the console and print their recommendations."""
    prefs, k = prompt_user_profile()
    print_recommendations("Your custom profile", songs, prefs, k=k)


def print_recommendations(label: str, songs, user_prefs: dict, k: int = 5) -> None:
    print(f"\n{'=' * 70}")
    print(f"{label}")
    print(f"prefs={user_prefs} k={k}")
    print("-" * 70)
    recommendations = recommend_songs(user_prefs, songs, k=k)
    if not recommendations:
        print("  (no recommendations)")
        return
    for song, score, explanation in recommendations:
        print(f"{song['title']} - Score: {score:.2f}")
        print(f"Reason: {explanation}")
        print()


def main() -> None:
    songs = load_songs("data/songs.csv")

    # Starter example profiles
    profiles = [
        ("Pop / happy / energetic", {"genre": "pop", "mood": "happy", "energy": 0.8}),
        ("Rock / sad / mid-energy", {"genre": "rock", "mood": "sad", "energy": 0.5}),
        ("Jazz / relaxed / chill", {"genre": "jazz", "mood": "relaxed", "energy": 0.3}),
        ("Hip-hop / confident / energetic", {"genre": "hip-hop", "mood": "confident", "energy": 0.8}),
        ("Synthwave / moody / mid-energy", {"genre": "synthwave", "mood": "moody", "energy": 0.75}),
        ("Folk / nostalgic / low-energy", {"genre": "folk", "mood": "nostalgic", "energy": 0.3}),
        ("Ambient / chill / very low-energy", {"genre": "ambient", "mood": "chill", "energy": 0.25}),
        ("Electronic / energetic / high-energy, acoustic averse", {"genre": "electronic", "mood": "energetic", "energy": 0.9, "likes_acoustic": False}),
        ("Metal / angry / high-energy", {"genre": "metal", "mood": "angry", "energy": 0.95}),
    ]
    for label, prefs in profiles:
        print_recommendations(label, songs, prefs)

    # Edge case profiles: designed to probe whether the scoring/ranking
    # logic can be tricked or produce unexpected results.
    edge_cases = [
        ("Edge case: empty preferences", {}, 5),
        (
            "Edge case: nothing in the dataset matches genre/mood",
            {"genre": "polka", "mood": "furious", "energy": 0.5},
            5,
        ),
        (
            "Edge case: energy preference out of [0, 1] range (high)",
            {"genre": "pop", "mood": "happy", "energy": 2.0},
            5,
        ),
        (
            "Edge case: energy preference out of [0, 1] range (negative)",
            {"genre": "pop", "mood": "happy", "energy": -1.0},
            5,
        ),
        (
            "Edge case: uppercase genre/mood (case sensitivity check)",
            {"genre": "POP", "mood": "HAPPY", "energy": 0.8},
            5,
        ),
        (
            "Edge case: whitespace-padded genre/mood",
            {"genre": " pop", "mood": "happy ", "energy": 0.8},
            5,
        ),
        ("Edge case: only likes_acoustic=True given", {"likes_acoustic": True}, 5),
        ("Edge case: only likes_acoustic=False given", {"likes_acoustic": False}, 5),
        (
            "Edge case: likes_acoustic=0 (falsy int, must not be treated as absent)",
            {"likes_acoustic": 0},
            5,
        ),
        (
            "Edge case: both acousticness and likes_acoustic given (acousticness should win)",
            {"genre": "pop", "acousticness": 0.9, "likes_acoustic": False},
            5,
        ),
        ("Edge case: k=0", {"genre": "pop", "mood": "happy", "energy": 0.8}, 0),
        ("Edge case: negative k", {"genre": "pop", "mood": "happy", "energy": 0.8}, -1),
        (
            "Edge case: k larger than the number of songs available",
            {"genre": "pop", "mood": "happy", "energy": 0.8},
            100,
        ),
        (
            "Edge case: explicit None values instead of absent keys",
            {"genre": None, "mood": None, "energy": None},
            5,
        ),
        (
            "Edge case: energy passed as a numeric string",
            {"genre": "pop", "mood": "happy", "energy": "0.8"},
            5,
        ),
        (
            "Edge case: unrelated extra keys should be ignored",
            {"genre": "pop", "favorite_color": "blue", "energy": 0.8},
            5,
        ),
    ]
    for label, prefs, k in edge_cases:
        print_recommendations(label, songs, prefs, k=k)

    run_interactive(songs)


if __name__ == "__main__":
    main()
