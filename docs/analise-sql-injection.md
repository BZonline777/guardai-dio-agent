# Análise de segurança — SQL Injection em `app.py`

Data: 2026-12-19
Escopo: função `login()` em `app.py` (código de laboratório para estudo).

## 1. Falha encontrada

**SQL Injection (CWE-89)** na construção da query, por concatenação direta de entrada do usuário:

```python
query = "SELECT * FROM usuarios WHERE usuario = '" + usuario + "' AND senha = '" + senha + "'"
cursor.execute(query)
```

Os valores digitados em `usuario` e `senha` são inseridos como texto puro dentro do comando SQL, sem nenhum tratamento. Qualquer caractere especial (aspa simples, `--`, `OR`) digitado pelo usuário passa a ser interpretado como parte do comando SQL, não como um dado.

## 2. Como seria explorado

O atacante digita, no campo **Usuario**:

```
admin' --
```

A query montada pelo código vira:

```sql
SELECT * FROM usuarios WHERE usuario = 'admin' --' AND senha = 'qualquer coisa'
```

Em SQL, `--` inicia um comentário até o fim da linha, então tudo depois dele (inclusive a checagem de senha) é descartado. A query executada de fato é:

```sql
SELECT * FROM usuarios WHERE usuario = 'admin'
```

Isso retorna a linha do usuário `admin` sem checar senha nenhuma. Como `fetchone()` retorna algo diferente de `None`, `login()` devolve `True` — **bypass completo de autenticação**, sem precisar saber a senha.

Uma variante ainda mais genérica, que nem exige saber um usuário válido:

```
' OR '1'='1' --
```

A condição `OR '1'='1'` é sempre verdadeira, então a query retorna a primeira linha da tabela inteira, autenticando como qualquer usuário existente.

Além do bypass de login, a mesma falha, dependendo do que a aplicação expõe depois, permite técnicas mais avançadas (UNION-based, blind SQLi por tempo ou booleano) para extrair dados de outras tabelas do banco.

## 3. Técnica MITRE ATT&CK

| Framework | Classificação |
|---|---|
| **MITRE ATT&CK** | **T1190 – Exploit Public-Facing Application** (tática *Initial Access*) |
| CWE (complementar) | CWE-89 – SQL Injection |
| CAPEC (complementar) | CAPEC-66 – SQL Injection |

O ATT&CK não tem uma sub-técnica específica só para "SQL Injection"; T1190 é o guarda-chuva correto para exploração de vulnerabilidades em código de aplicação visando acesso inicial/não autorizado — é a referência padrão usada em relatórios de pentest para esse tipo de achado.

## 4. Correção aplicada

Duas mudanças:

1. **Query parametrizada** — o valor do usuário nunca é concatenado na string SQL; é passado como parâmetro (`?`) para o driver `sqlite3`, que o trata sempre como dado, nunca como código.
2. **`with sqlite3.connect(...)`** — garante o fechamento da conexão mesmo se ocorrer uma exceção.

```python
import sqlite3

def login(usuario, senha):
    with sqlite3.connect("usuarios.db") as conn:
        cursor = conn.cursor()
        cursor.execute(
            "SELECT * FROM usuarios WHERE usuario = ? AND senha = ?",
            (usuario, senha)
        )
        resultado = cursor.fetchone()
    return resultado is not None
```

### Observação adicional (não aplicada neste código de laboratório)

O schema atual de `usuarios` aparentemente guarda a coluna `senha` em texto puro. Mesmo sem SQL Injection, se o arquivo `usuarios.db` vazar, todas as senhas ficam expostas. Em um sistema real, a senha deveria ser armazenada como hash (ex.: `werkzeug.security.generate_password_hash`) e a comparação feita com `check_password_hash`, em vez de comparar o valor em claro dentro do `WHERE`. Essa mudança não foi aplicada agora porque exigiria também alterar como o usuário é cadastrado/armazenado, fora do escopo pedido (corrigir a injeção).

## 5. Resultado da nova varredura após a correção

Ver conclusão no histórico da análise: a consulta parametrizada elimina o vetor de SQL Injection, pois a entrada do usuário passa a ser tratada pelo driver como valor de bind, nunca como fragmento de SQL — payloads como `admin' --` ou `' OR '1'='1' --` deixam de ter efeito sobre a estrutura da query e passam a ser comparados literalmente como string de usuário/senha.
