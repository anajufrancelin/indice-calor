# Índice de Calor

Aplicação web que calcula o índice de calor (sensação térmica) a partir de temperatura e umidade
e classifica o risco à saúde. Usa a regressão de Rothfusz (NWS), sem os ajustes finos para
umidade muito baixa ou muito alta, portanto é uma estimativa.

Projeto da AED N2 "Aplicação na Nuvem" (Arquitetura de Computadores II, PUC Goiás) - Grupo 2.

- Aplicação na nuvem: <COLE AQUI O LINK>
- Exemplo de API: `<LINK>/api/indice?temp=35&umidade=70`

## Pré-requisitos
- Docker instalado (ou Google Cloud Shell, que já traz Docker e gcloud)
- Conta em um provedor de nuvem (Google Cloud Run neste projeto)

## Rodar localmente
```bash
docker build -t indice-calor .
docker run --rm -p 8080:8080 indice-calor
# abrir http://localhost:8080
```

## Publicar no Google Cloud Run
```bash
gcloud auth login
gcloud config set project SEU_PROJETO
gcloud services enable run.googleapis.com cloudbuild.googleapis.com artifactregistry.googleapis.com
gcloud run deploy indice-calor --source . --region southamerica-east1 --allow-unauthenticated
```
O último comando imprime a URL pública do serviço.

## Prints das etapas
<INSIRA PRINTS: build, run local, deploy, aplicação aberta na URL da nuvem>

## Estrutura
- `app.py` - aplicação Flask (cálculo, API e página)
- `requirements.txt` - dependências
- `Dockerfile` - imagem do container
