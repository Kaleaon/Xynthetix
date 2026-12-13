"""Print the tendon force sensing design points and derived findings.

Run: python -m sensing   (from the repo root)
"""

from .tendon import summary

if __name__ == "__main__":
    print(summary())
