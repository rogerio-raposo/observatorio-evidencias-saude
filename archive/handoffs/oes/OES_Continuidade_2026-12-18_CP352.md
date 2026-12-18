# OES — CP352 | Q0 → Q1 demonstrada no piloto sintético

18/12/2026 · Recife · Antecessor [CP351](OES_Continuidade_2026-11-21_CP351.md). Base de elaboração [76eb2f8c](https://github.com/rogerio-raposo/observatorio-evidencias-saude/commit/76eb2f8c9b2fd1f2d6f7ed0f208a9a1d6a88742e). Conferir o HEAD atual da `main` a cada retomada.

## Resultado e limites

A4.6 está concluída no escopo técnico sintético. O [roteiro e as evidências](../../../docs/governance/OES_PF_I04_A44_ENSAIO_Q0_Q1.md) substituem a preparação pendente do CP351. O executor Django usou o PostgreSQL do Neon em janelas supervisionadas.

| Etapa | Evidência que permite encerrar |
| --- | --- |
| A · Persistência | Uma proposta criou a v2 e preservou a v1 histórica. O leitor verificou os dois recibos e o vínculo direto. |
| B · Idempotência | O mesmo comando recuperou o resultado. A mesma chave com justificativa divergente gerou conflito. As identidades e contagens foram preservadas. |
| C · Concorrência | Em outra questão sintética, o PostgreSQL confirmou a espera de B por A. A realizou a única transição e B recuperou o recibo esperado. A revisão independente confirmou uma v1 histórica, uma v2 vigente e um recibo por comando. |

As janelas estão encerradas. Não repetir Q0 ou Q1 para recompor evidências. A prova de C cobre uma disputa supervisionada pela mesma chave. Desempenho sob carga, recuperação de desastre e validação científica permanecem fora do alcance. Preservar M3-C e a branch de segurança do Neon.

Marco B OPEN, Q0 geral HARD HOLD, Q1 conectado HOLD, escrita HTTP bloqueada, E9 NO-GO, Fase 4 CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY e Fase 5 NOT_STARTED. Nenhuma autorização de execução, publicação adicional ou alteração de permissões decorre do checkpoint.

## Próxima atividade proposta

Avaliar offline como apresentar ao preparador uma prévia de Q2 e do roteamento preliminar a partir de Q1 confirmada, sem persistência ou envio HTTP.

A [view q2_routing](../../../applications/oes_web/evidence/views.py) exibe o [formulário](../../../applications/oes_web/evidence/forms.py) por GET para o preparador autorizado e retorna 423 para outros métodos. O [serviço offline](../../../applications/oes_web/evidence/pf_i03_q2_routing_offline.py) já confere a referência Q1. O [template](../../../applications/oes_web/evidence/templates/evidence/q2_routing.html) prevê uma proposta, mas o GET atual fornece apenas o formulário no caminho autorizado. A composição sequencial offline já foi exercitada no PF-I03.

A decisão funcional é como mostrar original, texto normalizado, versão de referência e proposta na mesma prévia sintética. Avaliar o reaproveitamento do serviço e do template com dados de teste. Verificar que uma referência incompatível ou um usuário sem permissão não recebe a proposta. Manter a indicação de admissibilidade não decidida, revisão científica não realizada e investigação não aberta. Não habilitar POST, persistir Q2, conectar ao Neon ou criar nova infraestrutura para essa avaliação.

## Retomada

1. Conferir `main`, [ponteiro](README.md), este CP352 e [STATE](../../../STATE.md). As orientações anteriores sobre iniciar C são históricas.
2. Aplicar [Documento 362, seção 5.2](../../../docs/governance/362-decisao-simplificacao-proporcional-governanca-tecnica-oes-cp329.md), [estratégia de trabalho](../../../docs/governance/OES_ESTRATEGIA_DESENVOLVIMENTO_CHATGPT_CODEX_GITHUB_2026-11-07.md) e [AGENTS.md](../../../AGENTS.md). Manter Django First e reutilizar evidências dentro do alcance demonstrado.
3. Consultar [contrato P2](../../../docs/governance/OES_Q0_OPERATIONAL_CONTRACT_P2.md) e o roteiro antes de qualquer proposta operacional. Uma nova operação conectada exige autorização específica.
