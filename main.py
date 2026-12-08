"""Deadweight — a four-line game pitch for The Hundred-Play Pitch Jam."""

import os

PITCH = (
    "Name: Deadweight\n"
    "Hook: You fly a rescue tug, and every part you jettison to survive "
    "stays in orbit forever, waiting to shred your next hull or anchor "
    "a slingshot.\n"
    "Core loop: Launch low on fuel, snap a tether onto orbiting scrap to "
    "whip toward a stranded pod, and jettison a shield or a tank mid-flight "
    "to shed mass before oxygen runs out.\n"
    "Why replay: Every ditched part locks into its exact orbit, choking the "
    "low lanes while deeper pods spawn past your fuel range, and the "
    "stranded crews radio for the pods only your junk can reach, so build "
    "grapple-chains from your own trash and whip the clutter down to "
    "burn up before run 100 seals the sky."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")
    print(PITCH)


if __name__ == "__main__":
    main()
