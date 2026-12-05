import requests


JOKE_API_URL = "https://official-joke-api.appspot.com/random_joke"


def get_random_joke():
    """Fetch one random joke from the Official Joke API."""
    response = requests.get(JOKE_API_URL, timeout=10)
    response.raise_for_status()
    joke = response.json()

    setup = joke.get("setup")
    punchline = joke.get("punchline")
    if not setup or not punchline:
        raise ValueError("The joke API returned an unexpected response.")

    return setup, punchline


def main():
    print("\n🎲 Random Joke Generator\n")
    try:
        setup, punchline = get_random_joke()
        print(setup)
        input("\nPress Enter for the punchline...")
        print(punchline)
    except (requests.RequestException, ValueError) as error:
        print(f"Could not fetch a joke: {error}")


if __name__ == "__main__":
    main()
