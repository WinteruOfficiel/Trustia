"""Small utility to print framed text blocks.

This module contains a small collection of sample phrases (in French)
and a helper function `print_blocks` that prints each phrase inside a
fixed-width framed block. 
"""

from typing import Dict, List

# Maximum width for output blocks
MAX_WIDTH = 100

phrases: Dict[str, str] = {
    "code_propre": "Le code propre facilite la maintenance",
    "tester": "Tester souvent évite beaucoup d erreurs",
    "ne_pas_afficher": "Cette phrase ne doit pas s afficher",
    "bon_code": "Un bon code doit rester simple et clair",
    "simplicite": "La simplicité améliore la qualité du code",
    "refactoriser": "Refactoriser améliore la compréhension"
}

def print_blocks(phrases: List[str], max_width: int = MAX_WIDTH) -> None:
    """Print a list of phrases inside a framed block.

    Each phrase is right-aligned within a line of width `max_width`.
    The function prints a top and bottom border made of '-' characters.

    Args:
        phrases: A list of strings to display.
        max_width: Maximum width of the printed block (int). Values larger
                   than the module `MAX_WIDTH` will be clipped.

    Returns:
        None
    """

    max_width = min(max_width, MAX_WIDTH)

    print('-' * max_width)
    # see: https://docs.python.org/3/library/string.html#formatstrings
    print('\n'.join(f"|{phrase.lower():>{max_width-2}}|" for phrase in phrases))
    print('-' * max_width)

if __name__ == "__main__":
    # Example blocks to display
    blocks: List[List[str]] = [
        ["code_propre"],
        ["tester"],
        ["ne_pas_afficher", "simplicite", "refactoriser"]
    ]

    for value in blocks:
        print_blocks([phrases[phrase] for phrase in value])
