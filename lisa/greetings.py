import argparse

AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"

def greet(name: str, verbose: bool) -> str:
    if verbose:
        return f"Hello {name}! How's it going?"
    return f"Hi {name}."


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("-v", "--verbose", action="store_true")
    parser.add_argument("-n", "--name", type=str, help="The name to greet.")
    args = parser.parse_args()

    name = args.name or "there"
    print(greet(name, args.verbose))


if __name__ == "__main__":
    main()
