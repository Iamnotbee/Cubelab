"""CubeLab Day 1: notation parser + move counter.

Your job today is only the two TODO functions.
Run this file after filling them in:  python move_counter.py
If all tests pass, you understand the core of your own project.
"""
import re

VALID_FACES = set("UDLRFB")

def parse_moves(text: str) -> list[str]:
    """Split a solution string into move tokens.

    Example: "R U R' U2" -> ["R", "U", "R'", "U2"]
    Hint: text.split() already does most of the work.
    TODO 1: return the list of tokens (ignore extra spaces).
    """
    return text.split()
    #raise NotImplementedError("TODO 1: split the text into tokens")
    
def count_moves(text: str) -> int:
    """Count moves in HTM (half-turn metric): R2 counts as 1 move.

    Example: "R U R' U2" -> 4
    TODO 2: use parse_moves(), check every token starts with a valid
    face letter in VALID_FACES, then return how many tokens there are.
    Raise ValueError if a token is not a real move, e.g. "X" or "R3".
    """
    tokens = parse_moves(text)
    for token in tokens:
        if token[0] not in VALID_FACES or not re.fullmatch(r"[A-Z](?:['2])?", token):
            raise ValueError(f"Invalid move: {token}")
    return len(tokens)
    #raise NotImplementedError("TODO 2: count the parsed moves")

if __name__ == "__main__":
    assert parse_moves("R U R' U2") == ["R", "U", "R'", "U2"]
    assert count_moves("R U R' U2") == 4
    assert count_moves("R2") == 1          # HTM: a half turn is 1 move
    # Your first real FMC attempt (31 Dec, 52 moves) as a test case:
    attempt_1 = ("D L R2 B2 D' L U' R F' D2 F L D' B D2 B F' D2 F L D2 "
                 "F' D F B D B' D B D' B' D2 B' L B L' B D B' D B D2 B' "
                 "L D L' D' L' F L F' D'")
    assert count_moves(attempt_1) == 52, count_moves(attempt_1)
    print("All tests passed. CubeLab Day 1 core is yours.")
