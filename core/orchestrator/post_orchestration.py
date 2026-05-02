from core.models.llms import Gemini25_Flash_Model, Gemini25_FlashLite_Model, gpt41_pro_model
from core.middlewares.model_selection import dynamicModelSelection
from core.messages.system_messages import (
    ideaGenerationMessage, hookGenerationMessage, ctaGenerationMessage, 
    draftGenerationMessage, valueInjectionMessage, postRefiningMessage
)
from langchain_core.messages import SystemMessage, HumanMessage
from langchain_core.output_parsers import StrOutputParser
import json

class OrchestratorWorkflow:
  
  def __init__(self):
     self.baseModel = Gemini25_FlashLite_Model
     self.state = {}
     self.debug = True
     
  def inputSchema(self):
    self.state = {
      "Task": "Create a LinkedIn post",
      "goal": input("Enter goal: "),
      "audience": input("Enter audience: "),
      "topic": input("Topic: "),
      "tone": input("Tone: "),
      "experience_text": input("Experience: "),
      "post_length": input("Length: "),
      "include_emojis": input("Include emojis? (yes/no): ").lower() == "yes",
      "hooks": True,
      "cta": True
    }
    return self.state
  
  # Select States
  def _select_states(self, keys):
    return {k: self.state.get(k) for k in keys if k in self.state}
  
  # Agent
  def _run_agent(self, system_prompt, context_schema, input_data, step_name):
    # Build messages directly (avoids template variable issues)
    messages = [
        SystemMessage(content=f"{system_prompt}\n\nRespond with ONLY valid JSON matching this schema:\n{json.dumps(context_schema, indent=2)}"),
        HumanMessage(content=json.dumps(input_data, indent=2))
    ]
    
    chain = self.baseModel | StrOutputParser()
    response = chain.invoke(messages)
    
    try:
        # Clean response
        clean = response.strip()
        
        # Remove markdown code blocks
        if "```json" in clean:
            clean = clean.split("```json")[1].split("```")[0]
        elif "```" in clean:
            clean = clean.split("```")[1].split("```")[0]
        
        result = json.loads(clean.strip())
        
        if self.debug:
            print(f"\n✅ [{step_name}] Success! Keys: {list(result.keys())}")
        
        return result
        
    except json.JSONDecodeError as e:
        print(f"\n❌ [{step_name}] JSON parse error: {e}")
        print(f"Response preview:\n{response[:500]}")
        return {k: "" if isinstance(v, str) else [] for k, v in context_schema.items()}
    except Exception as e:
        print(f"\n❌ [{step_name}] Unexpected error: {e}")
        return {k: "" if isinstance(v, str) else [] for k, v in context_schema.items()}
  
  # Step 1: Idea Framing
  def ideaFraming(self):
    input_data = self._select_states(["goal", "audience", "topic"])
    result = self._run_agent(
      ideaGenerationMessage,
      {"ideas": [], "selected_idea": ""},
      input_data,
      step_name="idea_framing"
    )
    self.state.update(result)
  
  # Step 2: Hook Generation
  def hookGeneration(self):
    input_data = self._select_states(["selected_idea", "goal", "audience", "topic", "tone"])
    result = self._run_agent(
      hookGenerationMessage,
      {"hooks": [], "selected_hook": ""},
      input_data,
      step_name="hook_generation"
    )
    self.state.update(result)
  
  # Step 3: First Draft Creation
  def postDrafting(self):
    input_data = self._select_states(["selected_idea", "selected_hook", "tone", "audience", "experience_text"])
    result = self._run_agent(
      draftGenerationMessage,
      {"draft": ""},
      input_data,
      step_name="post_drafting"
    )
    self.state.update(result)

  # Step 4: Incremental Value Injection 
  def valueInjection(self):
    input_data = self._select_states(["draft", "audience"])
    result = self._run_agent(
      valueInjectionMessage,
      {"draft": ""},
      input_data,
      step_name="value_injection"
    )
    self.state.update(result)

  # Step 5: CTA / Adding Value
  def ctaGeneration(self):
    input_data = self._select_states(["draft", "goal"])
    result = self._run_agent(
      ctaGenerationMessage,
      {"cta": [], "selected_cta": ""},
      input_data,
      step_name="cta_generation"
    )
    self.state.update(result)

  # Step 6: Final Post Refinement 
  def postRefining(self):
    input_data = self._select_states(["draft", "tone", "selected_cta"])
    result = self._run_agent(
      postRefiningMessage,
      {"final_post": ""},
      input_data,
      step_name="refining_post"
    )
    self.state.update(result)

  # Orchestrator 
  def run(self):
    try:
        self.inputSchema()
        self.ideaFraming()
        self.hookGeneration()
        self.postDrafting()
        self.valueInjection()
        self.ctaGeneration()
        self.postRefining()
        
        if "final_post" not in self.state:
            print("\n!!! WARNING: 'final_post' not found in state!")
            print(f"Available keys: {list(self.state.keys())}")
            return "Error: Post generation failed"
        
        return self.state["final_post"]
        
    except Exception as e:
        print(f"\n❌ Error in workflow: {e}")
        print(f"Current state keys: {list(self.state.keys())}")
        raise