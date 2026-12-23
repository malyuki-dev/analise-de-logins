# Análise de logins com Python

**Laboratório 01 de segurança defensiva** · Dados fictícios · Python 3.10 ou superior

Uma conta registra duas falhas de login e, em seguida, um acesso bem-sucedido. O que vale a pena investigar? Este projeto usa um arquivo CSV e uma regra simples de triagem para responder a essa pergunta.

[Examinar os eventos](eventos.csv) · [Ler o código](analisar.py) · [Ver o relatório](RELATORIO.md) · [Conferir os testes](test_analisar.py)

**Para começar sem programar**, baixe o projeto em **Code → Download ZIP**, extraia a pasta e abra `pratica.html` no navegador. A atividade funciona offline e tem três etapas com respostas comentadas. O GitHub exibe o código do HTML quando você abre o arquivo diretamente no repositório.

## 1. Leia os registros antes de executar o código

Abra [eventos.csv](eventos.csv). Cada linha representa um evento. Os horários estão em UTC e os endereços IP são reservados para exemplos.

| Horário UTC | Conta | IP | Evento | Significado |
|---|---|---|---|---|
| 09:10 | demo | 192.0.2.10 | `login_failed` | Falha ao entrar |
| 09:11 | demo | 192.0.2.10 | `login_failed` | Outra falha |
| 09:13 | demo | 192.0.2.10 | `login_success` | Entrada bem-sucedida |
| 09:19 | demo | 192.0.2.10 | `logout` | Saída |

Os registros de `bia` aparecem entre os de `demo` no arquivo original. Separe cada conta e IP antes de contar as falhas.

## 2. Aplique a regra à mão

A cada login bem-sucedido, volte **cinco minutos**, incluindo o segundo inicial. Conte as falhas da **mesma conta e do mesmo IP** desde o último sucesso dessa combinação. Duas ou mais falhas geram um alerta. Cada sucesso reinicia a contagem para o par. Uma saída não altera a contagem.

Esse limite foi escolhido para o exercício. Em um ambiente de trabalho, seria preciso avaliar o volume de alertas e os hábitos dos usuários antes de adotá-lo.

**Seu desafio** — Analise as quatro últimas linhas do CSV. Por que a conta `leo` não gera alerta às 09:22 nem às 09:27? Escreva uma hipótese antes de abrir o relatório.

## 3. Reproduza no Windows

1. No GitHub, escolha **Code → Download ZIP** e extraia a pasta. Se já tiver os arquivos no computador, use a pasta do projeto.
2. Abra o terminal nessa pasta, onde estão `analisar.py` e `eventos.csv`.
3. Execute os comandos abaixo, um de cada vez. Se necessário, use `py` no lugar de `python`.

```powershell
python --version
python analisar.py
python -m unittest -v
```

O programa usa apenas a biblioteca padrão, lê o arquivo local e imprime o resultado. Não precisa de contas, senhas, serviços externos ou pacotes adicionais.

```text
Eventos: 10 | Alertas: 1
Conta: demo | IP: 192.0.2.10
Falhas (UTC): 2026-12-01 09:10:00, 2026-12-01 09:11:00
Sucesso (UTC): 2026-12-01 09:13:00
```

## 4. Explique o alerta

Compare sua análise com o [relatório de triagem](RELATORIO.md). Separe o que foi observado, as explicações possíveis e os dados que faltam. A pergunta central é quem realizou o acesso. Esses quatro campos não identificam a pessoa.

## 5. Teste uma mudança

Em uma cópia local, altere **somente** o horário do último sucesso de `leo`, de `09:27:00` para `09:25:00`. Antes de executar de novo, calcule quantas falhas estarão na janela. O que muda se o horário passar a `09:25:01`?

Restaure o CSV original antes de rodar os nove testes. O teste do exemplo completo compara o resultado com os dados originais.

## Como o código está organizado

- `ler_eventos` valida o formato do CSV e ordena os registros por horário.
- `detectar` guarda uma fila de falhas por conta e IP, descarta as falhas vencidas e avalia cada sucesso.
- `resumo` mostra quantos eventos foram lidos e os horários que sustentam cada alerta.

Material de estudo guiado, desenvolvido com apoio de IA. Os nomes e os eventos foram simulados. Nenhum dado de usuário ou empresa real foi utilizado.
