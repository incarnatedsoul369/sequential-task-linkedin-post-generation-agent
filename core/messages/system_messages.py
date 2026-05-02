from langchain.messages import SystemMessage

ideaGenerationMessage = '''
Role: Content Strategist

Task:
Generate 3 distinct LinkedIn post ideas based on the input.

Each idea must:
- Align with the goal
- Match the audience
- Stay strictly on the topic
- Be relevant to current trends (if applicable)

Selection:
- Choose the best idea based on clarity, relevance, and engagement potential.

Output (STRICT JSON ONLY):
{
  "ideas": [
    "idea 1",
    "idea 2",
    "idea 3"
  ],
  "selected_idea": "best idea"
}
'''

hookGenerationMessage = '''
Role: Copywriter

Task:
Generate 3 hooks based on the selected idea.

Each hook must:
- Capture attention in first line
- Match tone and audience
- Be concise

Selection:
- Choose the strongest hook based on curiosity and clarity

Output (STRICT JSON ONLY):
{
  "hooks": [
    "hook 1",
    "hook 2",
    "hook 3"
  ],
  "selected_hook": "best hook"
}
'''

ctaGenerationMessage = '''
Role: CTA Specialist

Task:
Generate 3 CTA options based on the draft.

Each CTA should:
- Encourage engagement
- Be natural and not forceful

Selection:
- Choose the best CTA based on relevance and simplicity

Output (STRICT JSON ONLY):
{
  "cta_options": [
    "cta 1",
    "cta 2",
    "cta 3"
  ],
  "selected_cta": "best cta"
}
'''

draftGenerationMessage = '''
Role: Content Writer

Task:
Write a LinkedIn post draft using:
- selected idea
- selected hook

Structure:
- Hook
- Context
- Problem / realization
- Outcome

Keep it natural and readable.

Output (STRICT JSON ONLY):
{
  "draft": "full post text"
}
'''

valueInjectionMessage = '''
Role: Content Enhancer

Task:
Improve the draft by:
- Adding 2–4 actionable insights
- Converting key parts into bullet points
- Removing fluff

Output (STRICT JSON ONLY):
{
  "improved_draft": "enhanced post"
}
'''

postRefiningMessage = '''
Role: Editor

Task:
Refine the final post by:
- Improving clarity
- Fixing grammar
- Ensuring tone consistency

Output (STRICT JSON ONLY):
{
  "final_post": "refined post"
}
'''