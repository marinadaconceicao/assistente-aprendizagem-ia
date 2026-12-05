
# 📚 Assistente de Aprendizagem IA

## Sobre o projeto

Protótipo acadêmico desenvolvido no âmbito do Estágio
Supervisionado I do curso de Engenharia de Computação
do Centro Universitário Celso Lisboa.

A ferramenta utiliza Inteligência Artificial Generativa
para auxiliar estudantes na compreensão de conteúdos
acadêmicos de forma mais simples, prática e interativa.

## Motivação e pesquisa

O projeto surgiu a partir da identificação de dificuldades
enfrentadas por estudantes durante o estudo de conteúdos
acadêmicos disponibilizados em formato textual.

Foi realizada uma pesquisa exploratória com oito
participantes, obtendo os seguintes resultados:

- 100% relataram dificuldades com textos extensos
  pelo menos às vezes.
- 75% precisam reler conteúdos frequentemente ou sempre.
- 75% selecionaram vídeos explicativos.
- 62,5% selecionaram exemplos práticos.
- 87,5% afirmaram que utilizariam a ferramenta proposta.

Os resultados contribuíram para a definição das
funcionalidades iniciais do protótipo.

## Funcionalidades

- Carregamento e leitura de arquivos PDF.
- Inserção manual de textos.
- Explicações simplificadas.
- Geração de exemplos práticos.
- Resumos organizados por tópicos.
- Mapas mentais textuais.
- Esclarecimento de dúvidas.
- Download das respostas em formato TXT.
- Validação dos campos de entrada.

## Tecnologias utilizadas

- Python
- PyCharm
- Streamlit
- Google Gemini API
- Google GenAI
- PyPDF
- Python-dotenv
- Git e GitHub
- Google Forms

Modelo de IA: gemini-3.5-flash-lite.

## Como funciona

1. O estudante fornece um material de estudo.
2. A aplicação realiza a leitura do conteúdo.
3. O estudante seleciona a funcionalidade desejada.
4. O sistema envia o conteúdo e a instrução à API Gemini.
5. A IA processa a solicitação.
6. A resposta é apresentada na interface web.

## Como executar

É necessário possuir Python instalado, conexão com
a internet e uma chave de API do Gemini.

Clone o repositório e acesse a pasta do projeto.

Crie um ambiente virtual:

    python -m venv .venv

Ative o ambiente virtual no Windows:

    .\.venv\Scripts\Activate.ps1

Instale as dependências:

    python -m pip install -r requirements.txt

Crie um arquivo .env com base no .env.example
e insira sua própria chave de API.

Execute a aplicação:

    python -m streamlit run app.py

Acesse:

    http://localhost:8501

Caso ocorram falhas de renderização, desative
a tradução automática do navegador.

## Testes funcionais

| Funcionalidade | Resultado |
|---|---|
| Explicação simplificada | Aprovado |
| Exemplos práticos | Aprovado |
| Resumo por tópicos | Aprovado |
| Mapa mental textual | Aprovado |
| Esclarecimento de dúvidas | Aprovado |
| Carregamento de PDF | Aprovado |
| Download da resposta | Aprovado |
| Validação de campos vazios | Aprovado |

Os oito testes foram aprovados nos cenários avaliados
após as correções realizadas durante o desenvolvimento.

## Segurança

A chave de API é armazenada separadamente do
código-fonte, utilizando variáveis de ambiente.

O arquivo .env é excluído do versionamento
por meio do .gitignore.

Não devem ser enviados dados pessoais,
confidenciais ou materiais restritos à aplicação.

## Limitações

- Execução em ambiente local.
- Dependência da API Gemini.
- Mapas mentais exclusivamente textuais.
- Ausência de explicações em áudio.
- Ausência de integração com a Liga Online.
- Limitações na leitura de PDFs digitalizados.
- Pesquisa exploratória com amostra reduzida.
- Eficácia pedagógica ainda não avaliada formalmente.

## Melhorias futuras

- Geração de explicações em áudio.
- Mapas mentais gráficos.
- Exercícios interativos.
- Histórico de conversas.
- Aprimoramento da interface.
- Testes de usabilidade com estudantes.
- Avaliação da eficácia pedagógica.
- Estudo de integração com plataformas acadêmicas.

## Status

Versão 1.0 — Protótipo acadêmico funcional (MVP).

Projeto com possibilidade de continuidade no
Estágio Supervisionado II.

## Autora

Marina da Conceição de Freitas

Engenharia de Computação

Centro Universitário Celso Lisboa

Estágio Supervisionado I — 2026
