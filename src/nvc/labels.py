"""Схема міток OFNR × шакал/жираф (див. codebook.md)."""

COMPONENTS = ["O", "F", "N", "R", "NONE"]
STYLES = ["jackal", "giraffe", "neutral"]

FLAT_LABELS = [f"{c}_{s}" for c in ["O", "F", "N", "R"] for s in ["jackal", "giraffe"]] + ["NONE"]
FLAT2ID = {l: i for i, l in enumerate(FLAT_LABELS)}
ID2FLAT = {i: l for l, i in FLAT2ID.items()}


def to_flat(component: str, style: str) -> str:
    """Дві голови → плоска 9-класова мітка."""
    if component == "NONE" or style == "neutral":
        return "NONE"
    return f"{component}_{style}"


def from_flat(label: str) -> tuple[str, str]:
    if label == "NONE":
        return "NONE", "neutral"
    c, s = label.split("_", 1)
    return c, s


def binary_conflict(label: str) -> int:
    """1 = шакал (будь-який компонент), 0 = жираф або поза OFNR."""
    return int(label.endswith("_jackal"))
