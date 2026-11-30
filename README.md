# Índice de Calor

Aplicação web que calcula o índice de calor (sensação térmica) a partir da temperatura e da umidade
relativa e classifica o risco à saúde (de "Sem risco relevante" a "Perigo extremo").

Usa a regressão de Rothfusz (NWS), sem os ajustes finos para umidade muito baixa ou muito alta,
portanto o resultado é uma estimativa.

Projeto da AED N2 "Aplicação na Nuvem" - Arquitetura de Computadores II (PUC Goiás) - Grupo 2.

- **Aplicação na nuvem:** https://indice-calor.onrender.com/
- **Exemplo de API:** `<URL>/api/indice?temp=35&umidade=70`
- **Verificação de saúde:** `<URL>/health`

> Observação: o plano gratuito do Render desliga o serviço após alguns minutos sem uso. A primeira
> requisição depois disso pode demorar cerca de 30 a 50 segundos para responder.

## Estrutura do repositório

| Arquivo | Função |
|---|---|
| `app.py` | Aplicação Flask: cálculo, API e página web |
| `requirements.txt` | Dependências Python (Flask e gunicorn) |
| `Dockerfile` | Receita da imagem do container |
| `.dockerignore` | Arquivos que não entram na imagem |

## Pré-requisitos

- [Docker](https://www.docker.com/) instalado (para rodar localmente)
- Conta no [GitHub](https://github.com/) com este repositório
- Conta gratuita no [Render](https://render.com/) (cadastro com GitHub, sem cartão de crédito)

## Rodar localmente

Com o Docker em execução, na pasta do projeto:

```bash
docker build -t indice-calor .
docker run --rm -p 8080:8080 indice-calor
```

Abra no navegador:

- Página: http://localhost:8080
- API: http://localhost:8080/api/indice?temp=35&umidade=70
- Saúde: http://localhost:8080/health

Resultado esperado para temperatura 35 °C e umidade 70%: índice de calor de 50.3 °C, nível "Perigo".

Se a porta 8080 já estiver em uso, troque `-p 8080:8080` por `-p 9090:8080` e acesse `localhost:9090`.
Para encerrar o container, use `Ctrl+C`.

**Prints:**

<INSERIR PRINT: docker build concluído>

<INSERIR PRINT: docker run e página aberta em localhost>

## Publicar na nuvem (Render)

1. Suba o código para um repositório **público** no GitHub.
2. Em [render.com](https://render.com/), entre com a conta do GitHub.
3. Clique em **New → Web Service** e selecione este repositório.
4. Em **Language/Runtime**, escolha **Docker** (o Render usa o `Dockerfile` do repositório).
5. Em **Instance Type**, escolha **Free**.
6. Dê um nome ao serviço, escolha a região e clique em **Create Web Service**.
7. Acompanhe o log do build. Ao final, a URL pública aparece no topo da página do serviço, no formato
   `https://NOME.onrender.com`.

Caso o Render não detecte a porta, abra **Environment**, crie a variável `PORT` com o valor `8080`
e faça um novo deploy.

## Como testar

1. Abra a URL da aplicação, digite temperatura 35 e umidade 70 e clique em **Calcular**.
2. Acesse `<URL>/health`: deve retornar `{"status":"ok"}`.
3. Acesse `<URL>/api/indice?temp=35&umidade=70`: deve retornar índice 50.3 e nível "Perigo".
4. Acesse `<URL>/api/indice?temp=abc&umidade=1`: deve retornar erro 400 com mensagem de validação.
5. Abra a URL pelo celular usando dados móveis, para confirmar que funciona fora da rede local.

## Arquitetura

```
Usuário (navegador)
      │  HTTPS
      ▼
Render (plano gratuito)
  └─ Container Docker (python:3.12-slim)
       └─ gunicorn (1 worker, 4 threads)
            └─ Flask: "/", "/api/indice", "/health"
```

O Mapa de Arquitetura completo, com a justificativa de cada escolha, está em `MAPA_ARQUITETURA.md`
(ou no arquivo/imagem equivalente entregue junto com este repositório).
