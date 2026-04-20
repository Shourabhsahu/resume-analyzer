from utils.skill_data import REQUIRED_SECTIONS, BONUS_SECTIONS


def calculate_ats_score(analysis: dict) -> dict:
    score = 0
    breakdown = {}

    sections = analysis["sections"]
    required_found = sum(1 for s in REQUIRED_SECTIONS if sections.get(s, False))
    section_score = (required_found / len(REQUIRED_SECTIONS)) * 25
    bonus_found = sum(1 for s in BONUS_SECTIONS if sections.get(s, False))
    section_score += min(bonus_found * 2, 10)
    breakdown["sections"] = round(section_score, 1)
    score += section_score

    tech = len(analysis["skills"]["technical"])
    soft = len(analysis["skills"]["soft"])
    skill_score = min(tech * 2, 20) + min(soft * 2, 5)
    breakdown["skills"] = round(skill_score, 1)
    score += skill_score

    verb_count = analysis["action_verbs_count"]
    verb_score = min(verb_count * 1.5, 15)
    breakdown["action_verbs"] = round(verb_score, 1)
    score += verb_score

    if analysis["has_metrics"]:
        breakdown["quantified_results"] = 10
        score += 10
    else:
        breakdown["quantified_results"] = 0

    word_count = analysis["word_count"]
    if 300 <= word_count <= 900:
        len_score = 10
    elif 200 <= word_count < 300 or 900 < word_count <= 1200:
        len_score = 6
    else:
        len_score = 3
    breakdown["length"] = len_score
    score += len_score

    contact_score = 0
    if analysis["emails"]:
        contact_score += 5
    if analysis["phones"]:
        contact_score += 3
    if analysis["links"]:
        contact_score += 2
    breakdown["contact_info"] = contact_score
    score += contact_score

    total = min(round(score), 100)

    if total >= 80:
        grade = "A"
    elif total >= 65:
        grade = "B"
    elif total >= 50:
        grade = "C"
    elif total >= 35:
        grade = "D"
    else:
        grade = "F"

    return {
        "score": total,
        "grade": grade,
        "breakdown": breakdown,
        "max_possible": 100,
    }
