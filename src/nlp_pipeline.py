import re
import spacy
from utils.config import SPACY_MODEL
from utils.skill_data import TECHNICAL_SKILLS, SOFT_SKILLS, REQUIRED_SECTIONS, BONUS_SECTIONS

_nlp = None


def get_nlp():
    global _nlp
    if _nlp is None:
        try:
            _nlp = spacy.load(SPACY_MODEL)
        except OSError:
            import subprocess
            subprocess.run(["python", "-m", "spacy", "download", SPACY_MODEL])
            _nlp = spacy.load(SPACY_MODEL)
    return _nlp


def extract_email(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text)


def extract_phone(text: str) -> list[str]:
    return re.findall(r"[\+]?[\d\s\-\(\)]{10,15}", text)


def extract_links(text: str) -> list[str]:
    return re.findall(r"https?://[^\s,)]+", text)


def extract_skills(text: str) -> dict[str, list[str]]:
    text_lower = text.lower()
    found_technical = sorted([s for s in TECHNICAL_SKILLS if s in text_lower])
    found_soft = sorted([s for s in SOFT_SKILLS if s in text_lower])
    return {"technical": found_technical, "soft": found_soft}


def extract_entities(text: str) -> dict[str, list[str]]:
    nlp = get_nlp()
    doc = nlp(text[:100000])
    entities: dict[str, list[str]] = {}
    for ent in doc.ents:
        label = ent.label_
        if label not in entities:
            entities[label] = []
        if ent.text not in entities[label]:
            entities[label].append(ent.text)
    return entities


def detect_sections(text: str) -> dict[str, bool]:
    text_lower = text.lower()
    found = {}
    for section in REQUIRED_SECTIONS:
        found[section] = section in text_lower
    for section in BONUS_SECTIONS:
        found[section] = section in text_lower
    return found


def count_action_verbs(text: str) -> int:
    action_verbs = [
        "managed", "developed", "designed", "implemented", "led", "built",
        "created", "improved", "increased", "reduced", "optimized", "delivered",
        "launched", "achieved", "established", "coordinated", "analyzed",
        "resolved", "streamlined", "automated", "mentored", "spearheaded"
    ]
    text_lower = text.lower()
    return sum(1 for v in action_verbs if v in text_lower)


def has_quantified_results(text: str) -> bool:
    patterns = [r"\d+%", r"\$[\d,]+", r"\d+x", r"\d+\+"]
    return any(re.search(p, text) for p in patterns)


def analyze_resume(text: str) -> dict:
    return {
        "emails": extract_email(text),
        "phones": extract_phone(text),
        "links": extract_links(text),
        "skills": extract_skills(text),
        "entities": extract_entities(text),
        "sections": detect_sections(text),
        "action_verbs_count": count_action_verbs(text),
        "has_metrics": has_quantified_results(text),
        "word_count": len(text.split()),
    }
