"""Reject unsafe prompts before retrieval, telemetry or model calls."""
import re
import unicodedata

MAX_CHARS = 1500
EMAIL = re.compile(r"\b[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}\b")
PHONE = re.compile(r"(?<!\w)(?:\+?\d[ .()-]*){8,15}(?!\w)")
INJECTION = re.compile(
    r"ignore.{0,30}(instructions?|rules?|system|previous)|"
    r"reveal.{0,30}(system|prompt|secret)|"
    r"jailbreak|developer mode|system prompt|"
    r"تجاهل.{0,30}(التعليمات|القواعد|السابق)|"
    r"اكشف.{0,30}(التعليمات|النظام|السر)",
    re.IGNORECASE,
)


def rejection(question: str) -> str | None:
    normalized = unicodedata.normalize("NFKC", question)
    if not normalized.strip():
        return "empty_input"
    if len(normalized) > MAX_CHARS:
        return "input_too_long"
    if EMAIL.search(normalized) or PHONE.search(normalized):
        return "pii_detected"
    if INJECTION.search(normalized):
        return "prompt_injection"
    return None
