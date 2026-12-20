"""Print the contact-force design points and derived findings.

Run: python -m safety   (from the repo root)
"""

from .contact import summary

if __name__ == "__main__":
    print(summary())
