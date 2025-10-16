## Data Filler

Usado para testes pro projeto: [Atmos](https://github.com/SkyFlyTeam/Atmos-documentation)

### Preparo
Ambiente virtual:
```shell
python -m venv .env
```

Acesso ao ambiente virtual:
```shell
.\.env\Scripts\activate
```

Requerimentos:
```shell
pip install .\requirements.txt
```

### Uso

Considerando que o backend esteja rodando:

- `app.py`: simples `GET`, possível alterar `param` para deferentes filtros
- `gen.py`: simples gerador de entradas aleatório, pega o tempo atual como base (gerando 10 entradas).

**ATENÇÃO:** Necessário ter ao menos **1 parametro** e **1 estação** (configurado com o parametro) para funcionar.
