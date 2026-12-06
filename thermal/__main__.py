"""Print the reference-body power & thermal budget.

Run: python -m thermal   (from the repo root)
"""

from .budget import reference_body_budget

if __name__ == "__main__":
    print(reference_body_budget().summary())
