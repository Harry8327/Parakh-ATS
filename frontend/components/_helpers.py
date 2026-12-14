from typing import Tuple


def get_score_color(score: float) -> Tuple[str, str]:
    """Return (text_color, background_color) for a 0–100 score."""
    if score >= 80:
        return "#34D399", "rgba(16, 185, 129, 0.14)"  # green
    if score >= 60:
        return "#FBBF24", "rgba(245, 158, 11, 0.14)"  # orange
    return "#F87171", "rgba(239, 68, 68, 0.14)"      # red


def get_score_emoji(score: float) -> str:
    """Emoji that matches the score band — used in headlines."""
    if score >= 90:
        return "🌟"
    if score >= 80:
        return "✅"
    if score >= 70:
        return "👍"
    if score >= 60:
        return "⚠️"
    return "🔴"


def get_severity_style(severity: str) -> Tuple[str, str, str]:
    """
    Return (icon, text_color, background_color) for an IssueDetail severity.
    Matches the values the backend emits in `detailed_feedback[].severity_level`.
    """
    level = (severity or "").lower()
    if level in ("critical", "high"):
        return "🔴", "#F87171", "rgba(239, 68, 68, 0.14)"
    if level == "medium":
        return "🟡", "#FBBF24", "rgba(245, 158, 11, 0.14)"
    return "🟢", "#34D399", "rgba(16, 185, 129, 0.14)"