import google.generativeai as genai
from utils.config import GEMINI_API_KEY, LLM_MODEL

genai.configure(api_key=GEMINI_API_KEY)

SYSTEM_PROMPT = """You are an expert resume advisor and ATS specialist.
Given a resume analysis, provide actionable improvement suggestions.
Be specific, concise, and prioritize by impact.
Format your response with clear numbered suggestions."""


def get_suggestions(analysis: dict, ats_result: dict, resume_text: str) -> str:
    model = genai.GenerativeModel(
        model_name=LLM_MODEL,
        system_instruction=SYSTEM_PROMPT,
        generation_config=genai.GenerationConfig(
            temperature=0.4,
            max_output_tokens=1024,
        ),
    )

    prompt = f"""Resume Analysis Summary:
- ATS Score: {ats_result['score']}/100 (Grade: {ats_result['grade']})
- Score Breakdown: {ats_result['breakdown']}
- Technical Skills Found: {', '.join(analysis['skills']['technical'][:15]) or 'None detected'}
- Soft Skills Found: {', '.join(analysis['skills']['soft'][:10]) or 'None detected'}
- Sections Detected: {[k for k, v in analysis['sections'].items() if v]}
- Missing Sections: {[k for k, v in analysis['sections'].items() if not v]}
- Action Verbs Used: {analysis['action_verbs_count']}
- Quantified Results: {'Yes' if analysis['has_metrics'] else 'No'}
- Word Count: {analysis['word_count']}

Resume Text (first 2000 chars):
{resume_text[:2000]}

Provide 8-10 specific, actionable improvement suggestions to maximize ATS score and recruiter impact."""

    response = model.generate_content(prompt)
    return response.text
