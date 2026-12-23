# Relatório de triagem de autenticação

**Caso 01** · 1º de dezembro de 2026 · Horário UTC · Simulação

**Decisão inicial** — Verificar o acesso de `demo`. Os dados justificam uma checagem, mas são insuficientes para atribuir o acesso a outra pessoa.

## Evidências

A regra encontrou um alerta em dez eventos de três contas no [arquivo analisado](eventos.csv).

| Conta | Evidência | Resultado |
|---|---|---|
| `demo` | Duas falhas às 09:10 e 09:11 e um sucesso às 09:13, todos de `192.0.2.10`. | Um alerta. As duas falhas estão entre 09:08 e 09:13. |
| `bia` | Uma falha às 09:10:30 e um sucesso às 09:12, de `198.51.100.8`. | Uma falha fica abaixo do limite de duas. |
| `leo` | Falhas às 09:20 e 09:21 de `203.0.113.7`, seguidas de sucessos às 09:22 de `203.0.113.9` e às 09:27 de `203.0.113.7`. | O primeiro sucesso veio de outro IP. No segundo, a janela começou às 09:22, depois das duas falhas. |

O evento de saída de `demo` às 09:19 não mostra quais ações ocorreram após o login. Sem identificador de sessão, nem mesmo a associação entre a entrada e a saída é garantida.

## Hipóteses e verificação

| Hipótese | O que ajudaria a avaliar |
|---|---|
| A pessoa autorizada errou a senha e depois conseguiu entrar. | Confirmar se ela reconhece o acesso por um canal já conhecido e comparar dispositivo e horário com o histórico habitual. |
| Outra pessoa conseguiu entrar na conta. | Verificar o dispositivo, o resultado da autenticação multifator e possíveis alterações de senha, permissões ou dados de recuperação. |

Se a pessoa negar o acesso ou houver mudanças indevidas, encaminhar o caso para investigação com a linha do tempo e as evidências. Se ela reconhecer o acesso e os demais registros forem compatíveis, documentar a justificativa para o encerramento. Nenhuma dessas verificações adicionais foi feita nesta simulação.

## Limitações da regra

- Uma pessoa pode alternar entre redes e várias pessoas podem compartilhar um IP. O endereço de origem sozinho não identifica uma pessoa.
- A regra pode deixar passar sequências distribuídas entre vários IPs ou com intervalos maiores. O caso de `leo` mostra esse limite.
- Registros ausentes, relógios dessincronizados e falhas legítimas podem alterar a interpretação. A ausência de alerta não garante que o acesso foi legítimo.

## Inglês técnico

| Termo | Aplicação no caso |
|---|---|
| Failed login | Tentativa de login que falhou. |
| Successful login | Acesso realizado com sucesso. |
| Time window | Intervalo em que contamos as falhas. |
| Source IP | Endereço de origem registrado pelo sistema. |
| False positive | Alerta que, após verificação, corresponde a uma atividade legítima. |

**Resumo em inglês** — Two failed logins were followed by a successful login from the same IP address. More information is needed to identify who signed in.

[Voltar ao passo a passo](README.md)
