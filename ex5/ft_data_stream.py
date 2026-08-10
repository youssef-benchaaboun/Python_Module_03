import random
import typing


Event = tuple[str, str]


def gen_event() -> typing.Generator[Event, None, None]:
    """Yield random game events forever, one event at a time."""
    players = ["alice", "bob", "charlie", "dylan"]
    actions = [
        "run", "eat", "sleep", "grab", "move", "climb", "swim",
        "release", "use",
    ]
    while True:
        yield (random.choice(players), random.choice(actions))


def consume_event(events: list[Event]) -> typing.Generator[Event, None, None]:
    """Randomly remove and yield events until the supplied list is empty."""
    while len(events) > 0:
        event = random.choice(events)
        events.remove(event)
        yield event


def main() -> None:
    """Produce 1000 streamed events, then consume a list of ten events."""
    print("=== Game Data Stream Processor ===")
    event_stream = gen_event()
    for index in range(1000):
        player, action = next(event_stream)
        print(f"Event {index}: Player {player} did action {action}")
    events = [next(event_stream) for index in range(10)]
    print(f"Built list of 10 events: {events}")
    for event in consume_event(events):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {events}")


if __name__ == "__main__":
    main()
