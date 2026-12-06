<div align="center">
  <img src="static/ara303-mark.svg" alt="ARA 303" width="112" height="112" />
  <h1>ARA 303 — Calculus Agent</h1>
  <p><strong>Um tutor de cálculo diferencial e integral que explica o caminho até a resposta.</strong></p>
  <p>
    <img src="https://img.shields.io/badge/vers%C3%A3o-1.0.0-9c89ff?style=for-the-badge" alt="Versão 1.0.0" />
    <img src="https://img.shields.io/badge/Python-3.10%2B-70e6d1?style=for-the-badge&logo=python&logoColor=11131d" alt="Python 3.10+" />
    <img src="https://img.shields.io/badge/licen%C3%A7a-MIT-b5a3ff?style=for-the-badge" alt="Licença MIT" />
  </p>
</div>

## Cálculo com contexto

O ARA 303 transforma expressões em explorações guiadas. Escolha uma operação, informe a função e acompanhe uma explicação curta, organizada em etapas e acompanhada de uma observação matemática.

<div align="center">
  <img src="assets/preview.svg" alt="Prévia da interface do ARA 303 mostrando uma derivada resolvida em etapas" width="100%" />
  <br />
  <em>Uma interface tranquila para experimentar ideias e conferir resultados simbólicos.</em>
</div>

## Veja o raciocínio acontecer

<p align="center">
  <img src="assets/calculus-demo.gif" alt="Demonstração animada: a função x ao cubo é transformada em sua derivada 3x ao quadrado" width="720" />
</p>

## O que ele faz

| Modo | Pergunta que ajuda a explorar | Exemplo |
|---|---|---|
| **Derivada** | Como a função varia? | `x^3 + 2*x^2 - 5*x + 4` |
| **Integral** | Qual é uma primitiva da função? | `sin(x)*exp(x)` |
| **Limite** | A que valor a função se aproxima? | `1/(x^2-1)`, quando `x → 1` |

- Mostra a expressão interpretada, o resultado simplificado e etapas explicativas.
- Inclui lembretes sobre regras de cálculo para dar contexto ao resultado.
- Aceita operações aritméticas, potências e funções como `sin`, `cos`, `tan`, `sqrt`, `exp`, `log` e `abs`.
- Executa o motor simbólico no próprio serviço, sem exigir uma chave de API externa.
- Adapta-se a telas grandes e pequenas.

## Começar localmente

**Requisitos:** Python 3.10 ou superior.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn ara303.app:app --reload
```

Abra `http://127.0.0.1:8000` no navegador. A documentação interativa da API fica disponível em `/docs`.

### Rotas da API

- `GET /api/health` — estado do serviço e versão do agente.
- `POST /api/solve` — cálculo simbólico de derivada, integral ou limite.

Exemplo de solicitação:

```json
{
  "operation": "derivative",
  "expression": "x^3 + 2*x^2 - 5*x + 4",
  "variable": "x"
}
```

## Estrutura

```text
ara303/
  app.py       API FastAPI e serviço web
  engine.py    parser restrito e motor simbólico
static/
  index.html   interface do tutor
  styles.css   identidade visual responsiva
  app.js       interação e renderização das soluções
assets/
  preview.svg  prévia da aplicação
  calculus-demo.gif
```

## Tecnologia

**Python · FastAPI · SymPy · HTML · CSS · JavaScript**

## Licença

Distribuído sob a licença MIT. Consulte [`LICENSE`](LICENSE).
