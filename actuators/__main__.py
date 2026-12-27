"""Print the knee-extensor actuator model summary.

Run: python -m actuators   (from the repo root)
"""

from .knee import summary

if __name__ == "__main__":
    print(summary())
