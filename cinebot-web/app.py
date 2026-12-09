"""Serve a página (static/index.html) e o endpoint /api/llm que chama o LLM via Hugging Face (HF_TOKEN em Secret)."""
import os
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel
from huggingface_hub import InferenceClient

MODELO = "Qwen/Qwen2.5-72B-Instruct"
app = FastAPI()
cliente = InferenceClient(model=MODELO, token=os.environ.get("HF_TOKEN", "").strip() or None)


class Pedido(BaseModel):
    messages: list[dict]
    temperature: float = 0.3


@app.post("/api/llm")
def llm(p: Pedido):
    msgs = [{"role": m.get("role"), "content": str(m.get("content", ""))} for m in p.messages]
    if not msgs or any(m["role"] not in ("user", "assistant") for m in msgs) or sum(len(m["content"]) for m in msgs) > 16000:
        raise HTTPException(400, "pedido inválido")
    try:
        r = cliente.chat_completion(messages=msgs, max_tokens=450,
                                    temperature=max(0.0, min(p.temperature, 1.0)), top_p=0.9)
        texto = (r.choices[0].message.content or "").strip()
    except Exception as e:
        print("ERRO HF:", repr(e), flush=True)   # remova este print antes de publicar
        raise HTTPException(502, "falha na inferência")
    if not texto:
        raise HTTPException(502, "resposta vazia do modelo")
    return {"text": texto}


@app.get("/")
def raiz():
    return FileResponse("static/index.html")