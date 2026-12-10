#  CINEBOT

O presente trabalho utiliza de algumas informações das fichas técnicas dos filmes e das resenhas escritas pelos usuários retiradas do site Letterboxd, para recomendação de filmes através de um chatbot.

**Equipe:** Aline Sabel e Henrique André Oneda

**Fonte de Dados:** [Letterboxd](https://letterboxd.com/) 

**Link da Aplicação Web:** https://huggingface.co/spaces/line127/cinebot

**Palavras-Chaves:** Letterboxd; Recomendação; Chatbot

![alt text](45456.png)

**1. Em que medida os objetivos inicialmente propostos foram alcançados?**: Sim. Ele responde perguntas em português com base nas resenhas; retorna os filmes e resenhas de origem na busca; mantem memória ativa da conversa;

**2. Quais técnicas apresentaram resultados mais adequados ao problema investigado?** Detecção de gênero e filme por regras + filtro de busca; 

**3. As técnicas avançadas e os LLMs trouxeram melhorias ou novas possibilidades? Quais**: Consulta multilíngue, o LLM traduz a pergunta em português para palavras-chave em inglês, o que permite buscar numa base predominantemente em inglês

**4. Quais são as principais limitações técnicas e metodológicas?**

**5. Como a qualidade dos resultados foi verificada? Apresentem testes, métricas ou
exemplos**: Por meio dos testes de calibração, testando a detecção dos gêneros e outros tipos de perguntas 

![alt text](teste.png)
