---
title: Cinebot
emoji: 🎬
colorFrom: green
colorTo: blue
sdk: docker
app_port: 7860
pinned: false
short_description: Chatbot RAG de resenhas do Letterboxd (PLN, FURB)
---

# Cinebot
Aplicação web (Modalidade B) do trabalho de PLN. Página estática com a base de resenhas embutida (BM25 + detecção de gênero/filme + abstenção) e backend `/api/llm` que gera as respostas com Qwen2.5-7B-Instruct pela API de inferência do Hugging Face (modo API). Defina o Secret `HF_TOKEN`.
