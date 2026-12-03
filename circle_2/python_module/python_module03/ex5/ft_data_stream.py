import typing
import random


players = [
    "bob",
    "alice",
    "dylan",
    "charlie",
]


actions = [
    "run",
    "eat",
    "sleep",
    "grab",
    "move",
    "climb",
    "swim",
]


def gen_event(
    players: list[str], actions: list[str]
) -> typing.Generator[tuple[str, str], None, None]:
    while True:
        name = random.choice(players)
        action = random.choice(actions)
        yield (name, action)


def consume_event(
    events: list[tuple[str, str]],
) -> typing.Generator[tuple[str, str], None, None]:
    while events:
        idx = random.randrange(len(events))
        event = events.pop(idx)
        yield event


def main() -> None:
    print("=== Game Data Stream Processor ===")
    gen = gen_event(players, actions)
    for i in range(1000):
        event = next(gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")
    events: list[tuple[str, str]] = []
    for i in range(10):
        events += [next(gen)]
    print(f"Built list of 10 events: {events}")
    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    main()
