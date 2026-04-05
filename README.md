# CEP Lookup - Flask + Docker

API REST para consulta de CEPs brasileiros via [ViaCEP](https://viacep.com.br/), containerizada com Docker.

## Stack

- Python 3.11 + Flask
- Docker + Docker Compose
- Pytest

## Endpoints

| Método | Rota          | Descrição                  |
|--------|---------------|----------------------------|
| GET    | `/cep/<cep>`  | Consulta endereço pelo CEP |
| GET    | `/health`     | Health check               |

### Exemplo

```bash
curl http://localhost:5000/cep/01001000
```

```json
{
  "cep": "01001-000",
  "logradouro": "Praça da Sé",
  "bairro": "Sé",
  "localidade": "São Paulo",
  "uf": "SP"
}
```

## Executar com Docker

```bash
docker-compose up --build
```

## Executar localmente

```bash
pip install -r requirements.txt
python app.py
```

## Testes

```bash
pytest
```

## Autor

**Marcos Silva** — [LinkedIn](https://www.linkedin.com/in/marcosprogramador/)

## 📸 Evidências

<p align="center">
  <img src="docs/evidencia-card.svg" alt="Evidência do projeto" width="840">
</p>

