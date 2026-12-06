#!/usr/bin/env python3
"""Terminal choose-your-own-adventure for GHW Copilot challenge."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

SceneKey = str


@dataclass(frozen=True)
class Choice:
    key: str
    text: str
    next_scene: SceneKey | None  # None => quit from intro only


@dataclass
class Scene:
    title: str
    body: str
    choices: tuple[Choice, ...] = ()
    ending: str | None = None


def scene_intro() -> Scene:
    return Scene(
        title="The fork at midnight",
        body=(
            "You are at a crossroads under a copper moon. A sign reads:\n"
            "  NORTH — Whisperwood\n"
            "  EAST  — Neon District\n"
            "  DOWN  — Old server room (unauthorized)\n"
        ),
        choices=(
            Choice("1", "Go north into Whisperwood", "north"),
            Choice("2", "Head east toward neon lights", "east"),
            Choice("3", "Sneak into the server room", "down"),
            Choice("q", "Quit before the story begins", None),
        ),
    )


def scene_north() -> Scene:
    return Scene(
        title="Whisperwood",
        body="Mist coils around pines. Something hums in the roots.",
        choices=(
            Choice("1", "Listen to the hum", "listen"),
            Choice("2", "Run back to the crossroads", "run"),
        ),
    )


def scene_listen() -> Scene:
    return Scene(
        title="The hum resolves",
        body="",
        ending=(
            "The hum spells out your name in prime numbers. The forest grants you a quiet win:\n"
            "you leave with a story no debugger can reproduce. **You win.**"
        ),
    )


def scene_run() -> Scene:
    return Scene(
        title="Backpedal",
        body="",
        ending="You trip on a root and sprain your pride. The adventure ends in embarrassment.",
    )


def scene_east() -> Scene:
    return Scene(
        title="Neon District",
        body="Vendors sell RAM sticks next to ramen. A recruiter bot waves.",
        choices=(
            Choice("1", "Give a 30-second demo of your last project", "demo"),
            Choice("2", "Buy coffee and keep walking", "coffee"),
        ),
    )


def scene_demo() -> Scene:
    return Scene(
        title="Demo day, sidewalk edition",
        body="",
        ending=(
            "Your terminal ASCII art gets applause from three strangers and one cat.\n"
            "The bot files your contact as /dev/hope. **Side quest cleared.**"
        ),
    )


def scene_coffee() -> Scene:
    return Scene(
        title="Caffeine arc",
        body="",
        ending="You ship nothing but sleep well. Neutral ending.",
    )


def scene_down() -> Scene:
    return Scene(
        title="Server room",
        body="Racks blink. A label on the tallest machine: `prod-please-no`.",
        choices=(
            Choice("1", "Tail the logs", "read_logs"),
            Choice("2", "Yank the emergency power cord", "pull_cord"),
        ),
    )


def scene_read_logs() -> Scene:
    return Scene(
        title="Log tail",
        body="",
        ending=(
            "Every line is `INFO user=you action=learning`. The machine cheers you on.\n"
            "**Wholesome ending.**"
        ),
    )


def scene_pull_cord() -> Scene:
    return Scene(
        title="Lights out",
        body="",
        ending="Alarms. You hide behind a cardboard box labeled 'cloud'. **Game over.**",
    )


BUILDERS: dict[SceneKey, Callable[[], Scene]] = {
    "intro": scene_intro,
    "north": scene_north,
    "listen": scene_listen,
    "run": scene_run,
    "east": scene_east,
    "demo": scene_demo,
    "coffee": scene_coffee,
    "down": scene_down,
    "read_logs": scene_read_logs,
    "pull_cord": scene_pull_cord,
}

VALID_KEYS: dict[SceneKey, dict[str, SceneKey | None]] = {
    name: {c.key: c.next_scene for c in builder().choices}
    for name, builder in BUILDERS.items()
}


def render(scene: Scene) -> None:
    print()
    print("=" * 52)
    print(scene.title)
    print("=" * 52)
    if scene.body:
        print(scene.body)
    if scene.ending:
        print(scene.ending)


def read_choice(scene_key: SceneKey, scene: Scene) -> SceneKey | None:
    if scene.ending is not None:
        return None
    keys = VALID_KEYS[scene_key]
    print()
    for c in scene.choices:
        print(f"  [{c.key}] {c.text}")
    while True:
        raw = input("\nChoose: ").strip().lower()
        if raw in keys:
            return keys[raw]
        print("Invalid choice — pick one of:", ", ".join(sorted(keys)))


def play_once() -> None:
    key: SceneKey | None = "intro"
    while key is not None:
        builder = BUILDERS[key]
        scene = builder()
        render(scene)
        if scene.ending is not None:
            return
        key = read_choice(key, scene)


def main() -> None:
    print("GHW Copilot CYOA — choices are numbers (or q to quit at the start).")
    while True:
        play_once()
        again = input("\nPlay again? [y/N]: ").strip().lower()
        if again not in ("y", "yes"):
            print("Thanks for playing.")
            break


if __name__ == "__main__":
    main()