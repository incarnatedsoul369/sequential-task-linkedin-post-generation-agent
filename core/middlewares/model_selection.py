from core.models.llms import Gemini25_Flash_Model, gpt41_pro_model, Gemini25_FlashLite_Model
from langchain.agents.middleware import wrap_model_call, ModelRequest, ModelResponse
from core.tools.slow_print import slowPrint

@wrap_model_call
def dynamicModelSelection(request: ModelRequest, handler: ModelResponse):

  meta = {}

  if hasattr(request, "input") and isinstance(request.input, dict):
    meta = request.input.get("_meta", {})

  # fallback (important)
  if not meta and hasattr(request, "messages"):
    try:
      last_msg = request.messages[-1].content
      if isinstance(last_msg, dict):
        meta = last_msg.get("_meta", {})
    except Exception:
      pass

  tone = str(meta.get("tone", "")).lower()
  step = meta.get("step", "")

  # Heavy steps
  if step in ["post_drafting", "refining_post"]:
    slowPrint("High-quality model...")
    request.model = gpt41_pro_model

  # Tone-based
  elif any(k in tone for k in ["professional", "formal"]):
    slowPrint("Professional tone...")
    request.model = Gemini25_Flash_Model

  # Default
  else:
    slowPrint("Fast mode...")
    request.model = Gemini25_FlashLite_Model

  return handler(request)