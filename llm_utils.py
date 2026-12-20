import os, time, json
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
MODEL_ID = os.getenv("MODEL_ID", "SET_CURRENT_FLASH_MODEL_ID")

def client():
    key=os.getenv("GEMINI_API_KEY")
    if not key:
        raise RuntimeError("GEMINI_API_KEY is missing. Add it to your local .env file.")
    return genai.Client(api_key=key)

def generate(prompt, temperature=0.2, top_p=0.9, max_output_tokens=256, top_k=None, system_instruction=None):
    cfg={"temperature":temperature,"top_p":top_p,"max_output_tokens":max_output_tokens}
    if top_k is not None: cfg["top_k"]=top_k
    if system_instruction: cfg["system_instruction"]=system_instruction
    start=time.perf_counter()
    response=client().models.generate_content(model=MODEL_ID,contents=prompt,config=types.GenerateContentConfig(**cfg))
    usage=getattr(response,"usage_metadata",None)
    return {"text":response.text or "",
            "input_tokens":getattr(usage,"prompt_token_count",None),
            "output_tokens":getattr(usage,"candidates_token_count",None),
            "latency_seconds":time.perf_counter()-start}

def sentiment_prompt(tweet, technique, examples=None, order_name="original"):
    instruction="Classify the airline tweet as positive, neutral, or negative. Return only the label."
    if technique=="Zero-shot": return instruction+"\\nTweet: "+str(tweet)
    if technique=="One-shot": return "Example: 'The staff were wonderful!' -> positive\\n"+instruction+"\\nTweet: "+str(tweet)
    if technique=="Few-shot":
        examples=examples or []
        return "\\n".join([f"Example: {t!r} -> {lab}" for t,lab in examples])+"\\n"+instruction+"\\nTweet: "+str(tweet)
    if technique=="Role + JSON":
        return 'You are an airline customer-experience analyst. Return valid JSON only with key "sentiment" and value positive, neutral, or negative. Tweet: '+str(tweet)
    return "Carefully assess the overall sentiment. Give only the final label, not private reasoning.\\n"+instruction+"\\nTweet: "+str(tweet)

def parse_label(output):
    s=str(output).strip().lower()
    try:
        obj=json.loads(s)
        s=str(obj.get("sentiment","")).lower()
    except Exception:
        pass
    for label in ("positive","neutral","negative"):
        if s==label or (s.startswith(label) and len(s)<30): return label
    return "invalid"
