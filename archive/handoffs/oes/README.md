## Ponteiro atual — CP352 (2026-12-18)

**[CP352](OES_Continuidade_2026-12-18_CP352.md) · A4.6 concluída.** O [roteiro Q0 → Q1](../../../docs/governance/OES_PF_I04_A44_ENSAIO_Q0_Q1.md) registra a espera, a transição única e a recuperação por recibo no Neon. Nenhuma janela aberta. A prévia offline Q0 → Q1 → Q2 foi integrada pelo [PR #65](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/65) e validada em Chromium nas três larguras de referência; [CI offline pós-merge](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/50348460086) SUCCESS. Ver o adendo mais recente no [STATE](../../../STATE.md) para os testes e limites. Próximo encaminhamento proposto: avaliar offline a lacuna de armazenamento de Q2/Routing Record conforme o [contrato PF-I04](../../../docs/governance/315-pf-i04-contrato-minimo-piloto-funcional-candidato.md), sem autorizar implementação, execução conectada, persistência ou envio HTTP.

Conferir a `main` e o [STATE](../../../STATE.md) antes da retomada. Aplicar as leituras do CP352 e o [Documento 362, seção 5.2](../../../docs/governance/362-decisao-simplificacao-proporcional-governanca-tecnica-oes-cp329.md). Marco B OPEN, Q0 geral HARD HOLD, Q1 conectado HOLD, escrita HTTP bloqueada, E9 NO-GO, Fase 4 CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY e Fase 5 NOT_STARTED.

## Histórico — CP351 (2026-11-21)

O CP352 substitui as orientações de execução abaixo. **Checkpoint anterior** [CP351](OES_Continuidade_2026-11-21_CP351.md), integrado à `main` pelo [PR #56](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/56), após [PR #55](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/55). Base de elaboração `72c68b7cbb882e98b0fff086a46ccb4eaa494a89`; sempre aplicar Freshness Gate. Consolida PRs #51–#55, Django First Q0→Q1, recuperação histórica Q0, GRANT mínimo de UPDATE por coluna já executado e verificado no Neon e executor privado A4.4 ainda em HOLD. **Previsão original de novembro, superada pelo CP352:** preparação e autorização específica do ensaio PostgreSQL conectado Q0→Q1; nenhuma escrita experimental nova autorizada por este checkpoint. Preservar M3-C e branch Neon de segurança. **Gates inalterados:** Marco B OPEN; Q0 geral HARD HOLD; Q1 conectado HOLD; E9 NO-GO; Fase 4 CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY; Fase 5 NOT_STARTED. **Leituras obrigatórias:** CP351, [STATE.md](../../../STATE.md), Documento 362, estratégia ChatGPT–Codex–GitHub, AGENTS.md, contrato P2 e [roteiro A4.4](../../../docs/governance/OES_PF_I04_A44_ENSAIO_Q0_Q1.md).

**Continuidade em 16/12/2026.** Aplicar a [estratégia de trabalho com o ChatGPT Work](../../../docs/governance/OES_ESTRATEGIA_DESENVOLVIMENTO_CHATGPT_CODEX_GITHUB_2026-11-07.md). O CP351 era então o checkpoint vigente. A adoção não autoriza retomar o ensaio A4.4.

## Histórico — CP350 (2026-11-21)
**Checkpoint:** [CP350](OES_Continuidade_2026-11-21_CP350.md), sucessor do CP349. **Encerramento M3-C:** [registro técnico](../../../docs/governance/OES_M3C_ENCERRAMENTO_TECNICO_2026-11-21.md). A M3-C teve uma submissão Q0 sintética com `PERSISTED / Q0_RECORDS`, recibo e D3 confirmados e consulta GET posterior; logout realizado e janela Codespaces encerrada segundo operador. `main` de base `6029b39a71f7aa1cce1af6e137a34a5fde686ef7`; realizar Freshness Gate em nova conversa. Branch de segurança Neon preservada, sem restauração comprovada. **Nenhum gate geral promovido:** Marco B OPEN, Q0 geral HARD HOLD, Q1 conectado HOLD, E9 NO-GO, Fase 4 CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY, Fase 5 NOT_STARTED. Trabalho posterior: confirmar integração do [PR #49](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/49) no Freshness Gate e avaliar prioridades funcionais (especialmente perfis de acesso). Aplicam-se Documento 362, estratégia ChatGPT–Codex–GitHub e AGENTS.md.

## Ponteiro atual — CP349 (2026-11-17)
**Checkpoint de continuidade:** [CP349](OES_Continuidade_2026-11-17_CP349.md), sucessor do [CP348](OES_Continuidade_2026-11-08_CP348.md) histórico. Base de elaboração `main` `8e60491f9c99bd8ee48cbeafa26d6efb0354cb8b` ([PR #42](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/42)); confirmar HEAD pelo Freshness Gate em toda retomada.

**Leitura canônica obrigatória:** [Documento 362 — Simplificação proporcional](../../../docs/governance/362-decisao-simplificacao-proporcional-governanca-tecnica-oes-cp329.md), [Estratégia ChatGPT–Codex–GitHub](../../../docs/governance/OES_ESTRATEGIA_DESENVOLVIMENTO_CHATGPT_CODEX_GITHUB_2026-11-07.md) (inclui Contraditório Técnico Fundamentado) e [AGENTS.md](../../../AGENTS.md). ChatGPT coordena/revisa e prepara continuidade diretamente; Codex desenvolve/testa e publica quando expressamente autorizado; GitHub `main` persiste. Não inventar microgates ou exigir Codex para documentação simples.

**Estado atual:** P1/P2 offline e Django único integrados; Codespaces preparado; decisão HTTPS arquitetural aprovada sem ativação/homologação. Falha de namespace do sandbox Codex documentada e tolerada temporariamente pelo responsável, com isolamento e aprovações preservados. Marco B OPEN; Q0 geral HARD HOLD; Q1 conectado HOLD; E9 NO-GO; Fase 4 CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY; Fase 5 NOT_STARTED. **Próxima atividade:** testes offline consolidados HTTPS/Host/CSRF. CP348 permanece histórico, sem autorização para repetir ensaio sintético ou promover gates. As notas abaixo são históricas.

## Ponteiro atual — CP348 (2026-11-08)
**Checkpoint vigente:** [CP348](OES_Continuidade_2026-11-08_CP348.md), sucessor do [CP347](OES_Continuidade_2026-11-08_CP347.md) histórico. [PR #30](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/30) integrou o vínculo ORM restrito; [PR #31](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/31) integrou ativação delimitada em `b48360c862c33b42bc04c9800569a4da855eaff7`. [GitHub Actions #42491887254](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/42491887254) (`workflow_dispatch`, tentativa 1) concluiu `first-commit` SUCCESS com marcador **`RESULT/PERSISTED/Q0_RECORDS`** e recuperação separada SKIPPED. Evidência sintética pelo fluxo D1/D2/D3, sem auditoria SQL independente posterior dos cinco registros; não equivale a GO Q0 geral. Responsável confirmou exclusão das variáveis temporárias, sem verificação administrativa independente. Não repetir o ensaio nem reutilizar autorização; decisão CP347 permanece histórica e delimitada. Marco B OPEN; Q0 geral HARD HOLD; E9 NO-GO; Fase 5 NOT_STARTED. **As notas abaixo são históricas.**

## Ponteiro atual — CP347 (2026-11-08)
**Checkpoint vigente após integração:** [CP347](OES_Continuidade_2026-11-08_CP347.md), sucessor do [CP346](OES_Continuidade_2026-11-07_CP346.md), preservado como histórico. **Decisão aprovada:** [autorização administrativa para uma tentativa sintética Q0](../../../docs/governance/OES_Q0_PRIMEIRO_ENSAIO_PERSISTENTE_AUTORIZACAO_ADMINISTRATIVA_2026-11-08.md), sem exigir consumo atômico/durável, mas com risco de reexecução explicitamente reconhecido, SHA/manifesto fixos, no retry e reconciliação D3 obrigatória; **não autoriza commit ou despacho**. PRs #22–#28 integrados; atestação Django READ ONLY [#42483719306](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/42483719306) PASS. A branch Codex de primeiro commit persiste **somente localmente** e aguarda correção/revisão; nenhuma persistência Q0 demonstrada. Confirmar a exclusão das variáveis temporárias da atestação antes de novo despacho. Marco B OPEN; Q0 HARD HOLD; E9 NO-GO; Fase 5 NOT_STARTED. Notas abaixo permanecem históricas.

## Ponteiro atual — CP346 (2026-11-07)
**Checkpoint vigente:** [CP346](OES_Continuidade_2026-11-07_CP346.md), sucessor do [CP345](OES_Continuidade_2026-11-07_CP345.md) preservado como histórico. O [diagnóstico auth-only READ ONLY #42399226510](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/42399226510) concluiu `Q0_AUTH_DIAG_PASS_READ_ONLY_SYNTHETIC_IDENTITY`; o [ensaio rollback-only #42399992047](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/42399992047) concluiu `PASS_ROLLBACK_ZERO_RESIDUES` com reconciliação independente. Ambos executados no SHA `9f0df89f42e5cbc12ca816722afb679b14b3bba0`. Variáveis temporárias excluídas segundo confirmação do responsável, sem leitura administrativa independente; autorizações consumidas. Marco B OPEN; Q0 geral HARD HOLD; E9 NO-GO; Fase 5 NOT_STARTED; nenhum commit persistente Q0 autorizado. **Não usar as notas históricas abaixo como descrição do estado atual.**

## Esclarecimento incremental pós-CP345 — alcance da orientação de suporte (2026-11-07)
**Retificação interpretativa do responsável:** a orientação relacionada ao chamado OpenAI #18651432 para não repetir a operação pelo conector GitHub nem buscar canal alternativo destinava-se a evitar novas tentativas **somente para gerar evidências diagnósticas (gravações de tela)**. Não representa proibição geral de implementação isolada pelo Codex nem de edição legítima no GitHub. Respeitar eventuais recusas efetivas da plataforma; não repetir tentativas ou neutralizar controles. **Desenvolvimento local/testes offline não autorizam push, PR, merge, ativação do workflow ou execução conectada.** CP345 vigente; chamado não resolvido, ensaio não executado, `connected-trial if: false`, autorização nominal não consumida; Marco B OPEN, Q0 HARD HOLD, E9 NO-GO, Fase 5 NOT_STARTED.

## Atualização incremental pós-CP345 — PR #17 integrado (2026-11-07)
**Cobertura offline do ensaio Django–Q0:** [PR #17](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/17) integrado na `main` por squash merge `9105362068f90d61c533754005faa8c71011d460`. Três arquivos de testes ampliados sem mudar execução ou workflow. Codex relatou 38 testes offline direcionados PASS; revisão independente do diff realizada, testes não reexecutados. Workflow `.github/workflows/oes-django-q0-single-rollback-hold.yml` confirmado inalterado com `connected-trial if: false`. **CP345 continua vigente**; bloqueio #18651432 não resolvido, ensaio conectado pendente, autorização nominal não consumida. Marco B OPEN; Q0 HARD HOLD; E9 NO-GO; Fase 5 NOT_STARTED. Estratégia ChatGPT–Codex–GitHub permanece a regra das próximas entregas.

## Ponteiro atual — CP345 (2026-11-07)
**Checkpoint vigente:** [CP345](OES_Continuidade_2026-11-07_CP345.md). **Estratégia obrigatória de continuidade técnica:** [ChatGPT–Codex–GitHub](../../../docs/governance/OES_ESTRATEGIA_DESENVOLVIMENTO_CHATGPT_CODEX_GITHUB_2026-11-07.md) — ChatGPT coordena e revisa; Codex implementa em branch isolada e relata testes; push/PR, revisão independente e merge exigem decisões separadas; GitHub `main` é fonte persistente. PRs [#14](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/14), [#15](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/15), [#16](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/16) integrados; demonstrador Django adequado apenas a apresentação preliminar guiada, sem validação científica. **Retomada:** Freshness Gate, leitura do CP345 e reavaliação das macroatividades; ensaio Django–Q0 conectado continua não executado, workflow desabilitado, suporte OpenAI #18651432 sem solução comprovada. Marco B OPEN, Q0 HARD HOLD, E9 NO-GO, Fase 5 NOT_STARTED. Histórico abaixo deve ser lido como histórico, não como checkpoint vigente.

## Atualização funcional pós-CP344 — PR #16 integrado (2026-11-07)
**Entrega funcional consolidada:** [PR #16](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/16) integrado à `main` no commit `f30771bb5762e7ec2b49ca63978e7bbf8daee621`, após PRs #14 e #15. Nove arquivos alterados: linguagem e usabilidade, renderização HTML escapada e restrita da ficha N2, índice/navegação, mensagens HOLD distintas. O snapshot/hash e o conteúdo científico original permanecem imutáveis. Codex relatou 175 testes offline PASS e Chromium em três larguras; a revisão independente examinou o diff sem reproduzir os testes. **CP344 ainda referencia o ensaio Django–Q0 conectado (não executado)**; Marco B OPEN; Q0 geral HARD HOLD; E9 NO-GO; Fase 5 NOT_STARTED. Próxima prioridade: avaliação de encerramento técnico restrito do ciclo visual e replanejamento funcional, sem promoção científica.

## Atualização funcional pós-CP344 — PR #15 integrado (2026-11-07)
**Demonstrador Django:** [PR #15](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/15) integrado em `main` por squash merge `358c2feaef8f8aa4c1dae389a33fd54c5ce8ca21`, após o [PR #14](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/14). Apresentação sintética fixa Q0→Q1→Q2 em página única, preservando contratos, original, justificativa Q1, proposta metodológica Q2 e avisos de ausência de decisão científica; sem persistência, HTTP write ou Neon. Codex relatou 173 testes offline PASS e Chromium em três larguras; revisão de diff realizada, testes não reexecutados. **CP344 permanece referência técnica do ensaio conectado**, com workflow desabilitado e autorização nominal não consumida. Marco B OPEN; Q0 HARD HOLD; E9 NO-GO; Fase 5 NOT_STARTED. Próxima decisão: avaliação funcional da apresentação e prioridades, sem ativar execução conectada.

## Atualização funcional pós-CP344 — 2026-11-07
**Checkpoint técnico Django–Q0:** [CP344](OES_Continuidade_2026-10-29_CP344.md) permanece a referência do ensaio conectado, ainda não executado. **Avanço posterior:** [PR #14](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/14) integrado à `main` no commit `6d747014dbbef0b5745ecbf7c3049bd283e08e37`, com navegação comum do demonstrador Django, responsividade e testes offline relatados pelo Codex (48 PASS; não reexecutados nesta revisão). **Próximo incremento:** apresentação sintética visual Q0→Q1→Q2, somente demonstração offline e sem endpoints de escrita. Bloqueio da alteração do workflow sob suporte OpenAI #18651432 ainda sem desfecho; não tentar novamente. Marco B OPEN; Q0 HARD HOLD; E9 NO-GO; Fase 5 NOT_STARTED. Não criar novos microgates ou substituir CP344 por este registro incremental.

## Ponteiro atual — CP344 (2026-10-29)

**Checkpoint vigente:** [CP344](OES_Continuidade_2026-10-29_CP344.md). CI [40964845881](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40964845881) **303/303 PASS offline**; identidade sintética READ ONLY conectada [40962343481](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40962343481) PASS. CLI manual restrito preparado, workflow conectado **desabilitado**; ensaio com cinco INSERTs e ROLLBACK **não executado**, autorização nominal **não consumida**. **Retomada:** revisão final proporcional e integração ao workflow manual, sem mecanismo de tag Git ou microgates. Marco B OPEN; Q0 geral HARD HOLD; E9 NO-GO; Fase 5 NOT_STARTED.

## Ponteiro atual — CP343 (2026-10-29)

**Checkpoint vigente:** [CP343](OES_Continuidade_2026-10-29_CP343.md). CI 40950780938: 282/282 PASS offline. Ensaio rollback sintético autorizado, não executado. Protocolo pré-operacional publicado; execução NO-GO até fechar bloqueadores. Marco B OPEN; Q0 HARD HOLD; E9 NO-GO; Fase 5 NOT_STARTED.

## Ponteiro atual — CP342 (2026-10-29)

**Checkpoint vigente:** [CP342](OES_Continuidade_2026-10-29_CP342.md). Provisionamento sintético único [40903228787](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40903228787) PASS_POST_COMMIT após [40902960370](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40902960370) 268/268 PASS offline. Secret migrator excluído conforme responsável. Confirmação posterior READ ONLY [40905200153](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40905200153) PASS; frente sintética cadastral encerrada, sem login real ou Q0 conectado. Não repetir provisionamento. Marco B OPEN; Q0 HARD HOLD; E9 NO-GO; Fase 5 NOT_STARTED.

## Ponteiro atual — CP341 (2026-10-29)

**Checkpoint vigente:** [CP341](OES_Continuidade_2026-10-29_CP341.md). Django auth, writer e leitor: preflights conectados PASS; `django_auth` canônico; provisionamento e Q0 conectados HARD HOLD. CI [40900571707](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40900571707): **267/267 PASS offline**, SHA `10e7c912`. Secret temporário `OES_AUTH_MIGRATOR_PASSWORD` excluído conforme responsável. Marco B OPEN; E9 NO-GO; Fase 5 NOT_STARTED.

## Ponteiro atual — CP340 (2026-10-29)

**Checkpoint vigente:** [OES_Continuidade_2026-10-29_CP340.md](OES_Continuidade_2026-10-29_CP340.md). Leitor Django READ ONLY conectado **PASS** [Actions 40877254997](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40877254997), SHA `b44278b1`. ACL das cinco tabelas Q0 confirmada; secret `OES_PG_A4_READER_PASSWORD` **mantido por decisão do usuário**, sujeito a auditoria proporcional e validade da credencial. Escritor Django/commit ainda HARD HOLD; não repetir GRANTs nem validar novamente o leitor sem fato novo. Marco B OPEN, E9 NO-GO, Fase 5 NOT_STARTED.

## Ponteiro atual — CP339 (2026-10-29)

**Checkpoint vigente:** [OES_Continuidade_2026-10-29_CP339.md](OES_Continuidade_2026-10-29_CP339.md). Q0 Django ORM dormente, readback e falha pós-contexto; CI [40872403076](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40872403076) **257/257 PASS offline**. Sem commit ORM real; recuperação em memória não é durável. Próximo: composição mínima integrada e gate nominal antes de DML. Marco B OPEN, HARD HOLD, E9 NO-GO, Fase 5 NOT_STARTED.

## Ponteiro atual — CP338 (2026-10-29)

**Checkpoint vigente:** [OES_Continuidade_2026-10-29_CP338.md](OES_Continuidade_2026-10-29_CP338.md). Marco B orientado ao encerramento técnico-demonstrativo restrito, validação científica pendente. Django Q0 port e readback ainda dormentes; CI [40862416668](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40862416668) **253/253 PASS offline**, commit de referência `16a18407`. Sem integração conectada ou prova de commit deste port; **HARD HOLD**. Próximo: proposta nominal mínima de ensaio integrado autenticado Django–PostgreSQL, considerando a evidência histórica Q0 [40695250735](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40695250735) sem repetir o que já foi comprovado. Documento 362; Marco B OPEN; E9 NO-GO; Fase 5 NOT_STARTED.

## Ponteiro atual — CP337 (2026-10-29)

**Checkpoint vigente:** [OES_Continuidade_2026-10-29_CP337.md](OES_Continuidade_2026-10-29_CP337.md). PF-I03 Django First, A1–A4: revisão de suficiência e código de reconciliação ORM Q0 em alias READ ONLY independente, commits `23afaadb` e `79bd9c68`. **Somente revisão estática, sem CI posterior, sem execução DML e com escritor conectado HARD HOLD.** Preservar Q0 sintético legado; configuração executora e ativação ainda não implementadas. Próximo: revisar suficiência transacional e isolamento de credenciais antes de eventual gate nominal integrado. Documento 362 vigente; Marco B OPEN, E9 NO-GO, Fase 5 NOT_STARTED.

## Ponteiro atual — CP336 (2026-10-29)

**Checkpoint vigente:** [OES_Continuidade_2026-10-29_CP336.md](OES_Continuidade_2026-10-29_CP336.md). PF-I03 Django First: sessão científica Django READ ONLY [40816706429](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40816706429) SUCCESS; candidato ORM Q0 rollback-only ainda HARD HOLD, correção da reconciliação após falha validada offline [40819580824](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40819580824) SUCCESS. Secret READ ONLY declarado excluído; G2-P2-B encerrado, preservar Q0 sintético legado. **Próximo:** revisão proporcional da ativação temporária e configuração transacional separada, sem DML antes de novo gate. Marco B OPEN, E9 NO-GO, Fase 5 NOT_STARTED.

## Ponteiro atual — CP335 (2026-10-28)

**Checkpoint vigente:** [OES_Continuidade_2026-10-28_CP335.md](OES_Continuidade_2026-10-28_CP335.md). G2-P2-B encerrado tecnicamente no perímetro sintético: provisionamento [40773613528](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40773613528) `PASS_POST_COMMIT`; limpeza [40775904096](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40775904096) `PASS_CLEANUP_POST_COMMIT`; baseline 44/0/0/0/0 reconciliada pelo runner. Exclusão dos segredos efêmeros confirmada pelo responsável (não auditada independentemente). **Não repetir workflows.** Próxima prioridade: selecionar incremento substantivo Django First, proporcionalmente, sem promover gates. Marco B OPEN, E9 NO-GO, Fase 5 NOT_STARTED.

## Ponteiro atual — CP334 (2026-10-28)

**Checkpoint vigente:** [OES_Continuidade_2026-10-28_CP334.md](OES_Continuidade_2026-10-28_CP334.md). A11–A15: validação da configuração administrativa G2-P2-B permanentemente bloqueada, contrato puro de preflight administrativo, testes e CI [40755134420](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40755134420) SUCCESS. Sem conexão DML Neon ou workflow conectado habilitado. **G2-P2-B conectado HOLD; próximo incremento útil: evidência da sessão real em gate READ ONLY, sem criar novo executor de escrita.** Django First (Doc347) e simplificação proporcional (Doc362) preservados.

## Ponteiro atual — CP333 (2026-10-28)

**Checkpoint vigente:** [OES_Continuidade_2026-10-28_CP333.md](OES_Continuidade_2026-10-28_CP333.md). A6–A10 após CP332: preflight dentro de `transaction.atomic`, checagem de sessões e alias Django, contrato puro de baseline conectada e postflight; CI [40746209036](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40746209036) e [40748916868](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40748916868) SUCCESS. **G2-P2-B conectado HOLD; nenhuma execução DML Neon ou ativação de workflow conectado.** Documento 347 Django First e Documento 362 normativos; próximo passo revisão de suficiência proporcional.

## Ponteiro atual — CP332 (2026-10-28)

**Checkpoint vigente para retomada:** [OES_Continuidade_2026-10-28_CP332.md](OES_Continuidade_2026-10-28_CP332.md). A1–A5 após CP331: preflight administrativo já registrado, núcleo de provisionamento sintético Django-first preparado em SQLite, refatorado em serviço transacional interno e entrada offline fail closed; CI [40745400376](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40745400376) e [40745725023](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40745725023) SUCCESS. **G2-P2-B conectado HOLD, sem DML Neon, autorização conectada ou novo workflow.** Próximo passo: revisão técnica proporcional do contrato ORM, sem habilitar operações conectadas. Documento 347 Django First e Documento 362 vigentes.

## Ponteiro atual — CP331 (2026-10-28)

**Checkpoint vigente para retomada:** [OES_Continuidade_2026-10-28_CP331.md](OES_Continuidade_2026-10-28_CP331.md). G2-P1 conectado READ ONLY PASS, G2-P2-A inventário READ ONLY PASS, G2-P2-B testes offline 197/197 PASS, preflight administrativo de privilégios concluído com consultas pontuais (duas sequências adicionais e três DELETE confirmados). **Sem provisionamento DML no Neon.** Próximo passo: consolidar evidência final e preparar gate de DML controlado, sujeito a autorização explícita. Documento 362 e gates científicos preservados. Segredos B2-M1 e G2-P1 excluídos conforme confirmação do responsável.

# OES — Handoffs de Continuidade

**Status:** artefato operacional  
**Finalidade:** servir como **único ponteiro operacional** para a retomada do desenvolvimento do Observatório de Evidências em Saúde — OES.

## Atualização CP330 — Django auth PostgreSQL (2026-10-28)

- Gate A e B1 PASS; B2-P1 Django READ ONLY [40727429944](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40727429944) PASS; segredo B2-P1 excluído conforme declaração do responsável.
- **B2-M1 HOLD**, migrations PostgreSQL não autorizadas e não executadas; workflow manual desabilitado, segredo específico ainda não criado; CI offline [40729253488](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40729253488) 191/191 PASS.
- **Ponto exato:** aguardar deliberação nominal B2-M1, sem ativação nem execução antecipada. Documento 362 vigente e gates gerais preservados.

## Marco funcional posterior ao CP329 (histórico, superado para retomada) (2026-10-28)

- **Django–PostgreSQL somente leitura concluído:** run [40691185683](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40691185683) SUCCESS, três vínculos sintéticos e renderização HTML pelo Django; suíte offline 136/136 PASS na [40689017577](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40689017577). Segredo `OES_PG_A4_PASSWORD` excluído conforme confirmação do responsável, sem verificação independente de inventário.
- **Próxima atividade:** revisão offline objetiva do menor fluxo de escrita Django-first para Q0/Q1, sem executar SQL ou habilitar operação conectada. Documento 362 segue normativo; CP329 continua vigente; gates preservados.

## Arquitetura de continuidade

`Template canônico → README/pointer → checkpoint vigente → Freshness Gate → Diagnóstico de Continuidade → retomada controlada`

## Checkpoint vigente

**CP330 — 2026-10-28**

Arquivo:

`archive/handoffs/oes/OES_Continuidade_2026-10-28_CP330.md`

Checkpoint anterior:

`CP329`

Status:

> vigente para continuidade operacional, sujeito ao Freshness Gate.

## Template canônico

Utilizar:

`archive/continuity/OES_Template_Abertura_Continuidade.md`

em **Modo Continuidade**.

## Procedimento de retomada

1. consultar este `README.md` para identificar o checkpoint vigente;
2. consultar o template canônico;
3. ler integralmente o checkpoint indicado;
4. aplicar o Freshness Gate contra a branch `main`;
5. consultar `STATE.md` e documentos canônicos materialmente relacionados;
6. apresentar o Diagnóstico de Continuidade;
7. se não houver alteração material, retomar exatamente do **Ponto exato de retomada**;
8. se houver alteração material, registrar a divergência e ajustar o ponto de retomada conforme a documentação canônica.

## Prompt operacional de retomada

> Consulte no repositório `rogerio-raposo/observatorio-evidencias-saude` o arquivo `archive/continuity/OES_Template_Abertura_Continuidade.md` e utilize-o em **Modo Continuidade**. Consulte `archive/handoffs/oes/README.md` para identificar o checkpoint vigente e leia integralmente o handoff indicado. Aplique o Freshness Gate contra a branch `main`, apresente primeiro o Diagnóstico de Continuidade e, se não houver alteração material, retome do **Ponto exato de retomada** registrado no checkpoint vigente.

## Política de checkpoint

- checkpoints são snapshots autônomos e imutáveis;
- todo novo CP referencia o anterior;
- checkpoints antigos permanecem preservados;
- este README é o único ponteiro para o checkpoint vigente;
- somente este README contém o prompt operacional de retomada;
- correções materiais geram novo CP;
- handoffs são operacionais e não normativos;
- Freshness Gate e Diagnóstico de Continuidade são obrigatórios;
- documentação canônica vigente prevalece sobre o checkpoint em caso de conflito.

## Histórico

- **CP330 — 2026-10-28:** Django `django_auth`: A/B1/B2-P1 PASS; B2-M1 preparado, desabilitado e HOLD; CI 191/191 PASS; nenhuma migration Neon.

- **CP329 — 2026-10-28:** Decisão canônica 362 de simplificação proporcional; PF-I04/P4 autônomo deferido, evidências A41 preservadas; próxima atividade Django–PostgreSQL offline. Gates conectados inalterados.

- **CP290 — 2026-10-25:** Documento 295 consolida M1-A1–M1-A4: nove produtos, trajetória funcional candidata F1/Ficha N2, prioridade de reutilização de EvidenceSheetView e não duplicação de Django; comparação de primeiros usos é a próxima análise, nenhuma implementação autorizada.

- **CP289 — 2026-10-25:** P3-A1–A3 matriz e parecer de suficiência técnico-demonstrativa restrita aprovado; P3-A4 Documento 294 e decisão formal, Marco A encerrado restritamente, Marco B piloto amplo ainda aberto. Próxima reavaliação proporcional de macroatividades remanescentes.

- **CP287 — 2026-10-25:** P2-A1 proporcionalidade; P2-A2 alternativa B aprovada pelo proprietário; P2-A3 Documento 292 contrato estático segregado e critérios de aceite; P2-A4 especificação preparatória seguinte, sem implementação autorizada.

- **CP286 — 2026-10-25:** checkpoint preventivo para transição de conversa; P1-A3 encerrado offline via Doc. 291 (107/107 PASS); P2-A1 contrato de apresentação sintética segregada é próximo passo; sem pesquisadores vinculados, avaliação especializada diferida.

- **CP285 — 2026-10-25:** reavaliação de macroatividades prioriza demonstrador científico documental; auditoria funcional e visual Django; apresentação editorial publicada no commit `359a8d3c` e CI ainda pendente.

- **CP284 — 2026-10-25:** checkpoint preventivo: decisões Doc 287/288; D2-I-C teste de uma conexão sintética 99/99 PASS em CI 40194548767; próximo gate conectado apenas com autorização. Conversa atual permanece aberta.

- **CP283 — 2026-10-25:** D2-I-B Django–E6 composição offline; CI 40192039182, 50/50 PASS. Gate conectado não executado.

- **CP282 — 2026-10-25:** D2-I-A 39/39 PASS, D2-I-B contrato de serviço 46/46 PASS (ambos offline); composição efetiva dos adaptadores pendente; conexão e captura factual bloqueadas.

- **CP281 — 2026-10-25:** deferimento G2-I2 ao piloto integrado aprovado pelo proprietário (Documento 285); validação conectada obrigatória antes da captura factual; D2 prossegue com mapeamento e integração mínima, sem mudar gates.

- **CP280 — 2026-10-24:** G2-I1 credenciais transitórias e ACL verificadas, execução 40140467057 FAIL, segunda tentativa bloqueada, limpeza grantor-aware PASS e identidades excluídas; autenticação independente inconclusiva, G2-I2 e factual bloqueados.

- **CP276 — 2026-10-24:** A1 localizou a proveniência PG-A4 em `provenance.record`, vinculada por `target_version_uuid` à projeção Django; `evidence.result_source=0` é outra tabela, sem demonstrar perda. Persistência atual do UUID não reatestada. A2 recomendou encerramento técnico restrito de B2 (SET ROLE, 18 bytes, hash/limpeza PASS), sem autenticação independente ou integração Python. A3 delimitou desenho não executável de integração offline G1 e conectada sintética G2 sujeita a autorização própria. E6-G1 factual segue bloqueado; STOP.

- **CP275 — 2026-10-24:** D2-E6 adaptador offline e integração sintética 63/63 PASS; B1 ACL atestada; B2 INSERT sintético, leitura privada 18 bytes/SHA e limpeza PASS; grants restaurados e tabela vazia; quarto invariante PG-A4 de proveniência ainda a identificar; E6-G1 factual bloqueado.

- **CP274 — 2026-10-24:** retenção e armazenamento privado dos JSONs; esquema PostgreSQL piloto sintético criado, isolamento PG-A4 e rollback PASS; testes dos papéis E6 pendentes; captura factual bloqueada.

- **CP273 — 2026-10-24:** PG-A4 encerrado restritamente; D2-E6 pré-upload 38/38 PASS; captura factual bloqueada.
- **CP271 — 2026-10-24:** PG-A3 sintético em Neon, schema baseline/003 e testes com rollback; antecede PG-A4.
- **CP272 — 2026-10-24:** PG-A4 G0/G1/G2-A validados; G2-B fixture com 2 Studies, 2 Reports, 3 vínculos e 1 proveniência já persistida no Neon; leitura Django relacional pendente.

- **CP270 — 2026-10-24:** E6-A3, artifact sintético baixado, hashes verificados e bloqueio factual preservado.

- **CP269 — 2026-10-24:** E5-A2–A6, política GitHub, testes PASS e arquivamento sintético, integração pendente.

- **CP01 — 2026-10-03:** checkpoint inaugural; documentos 00–03 e 10; retomada no Documento 11.
- **CP02 — 2026-10-03:** consolida Documento 11; retomada no Documento 12.
- **CP03 — 2026-10-03:** consolida Documento 12; retomada no Documento 13.
- **CP04 — 2026-10-03:** consolida Documento 13; retomada no Documento 14.
- **CP05 — 2026-10-03:** consolida Documento 14; retomada no Documento 15.
- **CP06 — 2026-10-03:** consolida Documento 15; retomada no modelo conceitual de dados.
- **CP07 — 2026-10-03:** consolida Documento 20; transição para Fase 2.
- **CP08 — 2026-10-03:** consolida Documento 21; retomada na validação arquitetural.
- **CP09 — 2026-10-03:** consolida validação arquitetural, integridade e GATE F2-A.
- **CP10 — 2026-10-03:** consolida OES-H1/OES-P1; retomada na PoC-S1.
- **CP11 — 2026-10-03:** consolida PoC-S1; F2-B pendente.
- **CP12 — 2026-10-03:** consolida plano F2-B, versionamento, provenance e hardening.
- **CP13 — 2026-10-04:** GATE F2-B PASS; retomada na revisão de promoção.
- **CP14 — 2026-10-04:** revisão dos 15 critérios; retomada na PoC-S4.
- **CP15 — 2026-10-04:** PoC-S4 PASS; retomada na PoC-S5.
- **CP16 — 2026-10-04:** PoC-S5 PASS, matriz 15/15, OES-P1 promovido; Fase 2 encerrada.
- **CP17 — 2026-10-04:** Documento 40; retomada na Ficha de Evidência.
- **CP18 — 2026-10-04:** especificação da Ficha; retomada no contrato de dados.
- **CP19 — 2026-10-04:** contrato de dados/migration 006 PASS; retomada no EvidenceSheetView.
- **CP20 — 2026-10-04:** EvidenceSheetView PASS; retomada no template operacional.
- **CP21 — 2026-10-04:** template inicial PASS; retomada no caso real N2.
- **CP22 — 2026-10-04:** reconciliação 008/009/Documento 55 e hardening; retomada na materialização do Caso Real 01.
- **CP23 — 2026-10-04:** PASS ponta a ponta em pré-publicação; retomada no gate de revisão.
- **CP24 — 2026-10-04:** pacote de revisão preparado; revisão humana real pendente.
- **CP25 — 2026-10-04:** HRG-T01–T06 PASS; revisão humana real ainda pendente.
- **CP26 — 2026-10-04:** modelo A0–A3 e verificação metodológica adversarial; Caso Real 01 em A1.
- **CP27 — 2026-10-04:** reconcilia Documentos 65–66; owner approval pendente.
- **CP28 — 2026-10-04:** consolida owner approval explícita, Caso Real 01 em **A2/published**, PASS do run 37229070210 e retoma na especificação científica e funcional da **Resposta de Evidência — N1**.
- **CP29 — 2026-10-05:** consolida Documentos 68–71, migration 012, EvidenceResponseView candidata e ER-T01–T14 em PASS; retomada na formalização do contrato de renderização **EvidenceResponseView**.
- **CP30 — 2026-10-05:** consolida Documentos 72–74, EvidenceResponseView formalizada, template N1 v0.1 em PASS no run 37357423887; retomada no **Caso Real N1**.
- **CP31 — 2026-10-05:** fecha a trilha inicial da **Resposta de Evidência N1** com Caso Real N1-01 em **A2/published**, run final 37362554094 PASS; retomada na especificação científica e funcional do **Evidence Scan N0**.
- **CP32 — 2026-10-05:** consolida Documentos 86–89, migration 013, EvidenceScanView e ES-T01–T15 em PASS; retomada no **contrato de renderização do Evidence Scan N0**.
- **CP33 — 2026-10-05:** fecha a trilha inicial do **Evidence Scan N0** com Caso Real N0-01 em **A1 interno**, run final 37382201584 PASS; retomada na especificação científica e funcional da **Síntese Rápida de Evidências — N3**.
- **CP34 — 2026-10-05:** consolida Documentos 99–102, migration 014, RapidEvidenceSynthesisView e RS-T01–T15 em PASS; retomada no **contrato de renderização da Síntese Rápida N3**.
- **CP35 — 2026-10-05:** consolida Documentos 103–105, template/renderização N3 e F3-RS-TEMPLATE em PASS; retomada no **Caso Real N3 experimental**.
- **CP36 — 2026-10-06:** fecha o **Caso Real N3-01** em A0 experimental após dois adversariais `REVISE`, com bloqueio metodológico por cobertura bibliográfica insuficiente; retomada na **Revisão de Evidências — N4**.
- **CP37 — 2026-10-06:** consolida Documentos 115–118, migration 015, EvidenceReviewView e ER4-T01–T25 em PASS; retomada no **contrato de renderização/template da Revisão de Evidências N4**.
- **CP38 — 2026-10-06:** fecha a trilha técnica inicial da **Revisão de Evidências N4** com template/renderização em PASS; retomada no **Infrastructure Readiness Gate de um Caso Real N4 experimental**.
- **CP39 — 2026-10-06:** registra **N4 Infrastructure Readiness Gate = NOT_READY**, sem abertura de Caso Real N4; retomada na **especificação científica e funcional do Mapa de Evidências**.
- **CP40 — 2026-10-06:** consolida os Documentos 123–125 do **Mapa de Evidências**, registra a camada `mapping` e o contrato de dados v0.1; retomada na **migration 016 + fixture + testes + rebuild + S5**, antes de qualquer template.
- **CP41 — 2026-10-06:** registra **PASS técnico do contrato do Mapa de Evidências**, Documento 126, run 37464023391 e rebuild through migration 016; retomada no **Documento 127 — contrato de renderização do EvidenceMapView**.
- **CP42 — 2026-10-06:** registra o Documento 127 e **Projection Readiness Gate = NOT_READY para template**; retomada na migration aditiva da EvidenceMapView 0.1.
- **CP43 — 2026-10-06:** registra **Projection Readiness Gate = READY**, migration 017, EMV-T01–T11 e rebuild through migration 017; retomada na **Especificação do Template Operacional do Mapa de Evidências**.
- **CP44 — 2026-10-06:** registra **PASS da camada de apresentação do Mapa**, Documento 130 e run 37467388595; retomada no **Readiness Gate pré-Caso Real**, separando rota exploratória da rota formal.
- **CP45 — 2026-10-06:** registra **rota exploratória READY_WITH_DOCUMENTED_CONDITIONS / rota formal NOT_READY** e autoriza o **MAP-01**; retomada no protocolo do caso.
- **CP46 — 2026-10-06:** fecha protocolo, inventário e codebook do **MAP-01** antes da persistência; retomada na criação controlada do caso no banco.
- **CP47 — 2026-10-06:** corrige a identidade arquitetural do MAP-01: Question/Investigation próprias + N3-01 como `source_corpus`; retomada na migration 018.
- **CP48 — 2026-10-06:** registra **PASS do suporte a source_corpus**, migration 018, EMVSC-T01–T05 e rebuild through migration 018; retomada na persistência real do MAP-01.
- **CP49 — 2026-10-06:** encerra o **MAP-01 em A1 interno / não publicável**, com render e rebuild em PASS; retomada na **Especificação Científica e Funcional do Overview de Revisões**.
- **CP50 — 2026-10-06:** fecha especificação científica e arquitetura do **Overview de Revisões**; retomada no **Contrato de Dados v0.1**.


- **CP51 — 2026-10-06:** fecha o Contrato de Dados v0.1 do Overview de Revisões; retomada na migration 019, fixture e testes OV-T01–T33.


- **CP52 — 2026-10-06:** registra migration 019 estruturalmente validada, regressões/rebuild em PASS; retomada na fixture formal do Overview + OV-T01–T33.


- **CP53 — 2026-10-06:** registra PASS técnico do contrato do Overview de Revisões, OV-T01–T33 e rebuild/regressões; retomada no contrato de renderização da `OverviewOfReviewsView`.


- **CP54 — 2026-10-06:** define contrato de renderização do Overview e Projection Readiness **NOT_READY**; retomada na migration 020 + OVR-T01–T12.


- **CP55 — 2026-10-06:** Projection Readiness do Overview = READY após migration 020 + OVR-T01–T12; retomada na especificação formal do Template Operacional.


- **CP56 — 2026-10-06:** especificação do Template Operacional do Overview concluída; retomada na implementação dos quatro arquivos da camada de apresentação e integração S5.


- **CP57 — 2026-10-06:** camada de apresentação do Overview v0.1 validada em PASS; retomada no readiness pré-caso real, sem abertura de Caso Real antes do gate.


- **CP58 — 2026-10-06:** readiness pré-caso real do Overview fechado; developmental = READY_WITH_DOCUMENTED_CONDITIONS, formal = NOT_READY; retomada na qualificação do subconjunto secundário N3-01 como corpus candidato.


- **CP59 — 2026-10-06:** subconjunto secundário N3-01 rejeitado como UNSUITABLE para OVR-01; retomada na seleção/qualificação de novo corpus candidato.


- **CP60 — 2026-10-06:** corpus dCBT-I qualificado como SUITABLE_WITH_CONDITIONS para OVR-01 developmental; retomada na preparação do protocolo, sem ReviewItems/membership ainda.


- **CP61 — 2026-10-06:** protocolo developmental OVR-01 dCBT-I concluído; retomada em C1–C4 sem criar ainda entidades reais do Overview.


- **CP62 — 2026-10-06:** C1 PASS / C2 BLOCKED / C3 PASS / C4 PASS para OVR-01 dCBT-I; retomada em C2 + C5–C6 preparatórios, sem persistir membership.


- **CP63 — 2026-10-06:** codebook Study/Report + matriz preliminar de membership persistidos; C5/C6 IN_PROGRESS, CCA ainda proibido; retomada na resolução de aliases e fechamento da matriz.

- **CP64 — 2026-10-06:** corrige identidade Eigl/Hinterberger e aliases prioritários; C5/C6 continuam em progresso.
- **CP65 — 2026-10-06:** consolida listas Hwang/Nazari e multiple-report clusters; retomada no fechamento Study-level.
- **CP66 — 2026-10-06:** fecha C5–C6; matriz = 59 Study candidates / 86 occurrences; retomada em C7–C8.
- **CP67 — 2026-10-06:** fecha C7 e prepara C8; retomada em C9–C12.
- **CP68 — 2026-10-06:** fecha C9–C12; C2 permanece blocker explícito; retomada no gate consolidado.
- **CP69 — 2026-10-06:** gate pré-persistência = READY_WITH_AMENDMENT_REQUIRED; retomada na Emenda 01.
- **CP70 — 2026-10-06:** Emenda 01 + micro-gate concluídos; OVR-01 = **READY_TO_PERSIST_DEVELOPMENTAL_A0**; retomada na persistência real controlada e validação pós-persistência.
- **CP71 — 2026-10-06:** OVR-01 persistido e validado em **A0 developmental**, OVR01-T01–T14/render/rebuild em PASS; retomada na verificação metodológica adversarial antes de eventual A1.

- **CP72 — 2026-10-06:** encerra o **OVR-01 em A1 interno / não publicável** após adversarial REVISE, correções, segunda passagem PASS e S5/rebuild em PASS; retomada na **Especificação Científica e Funcional do Monitor de Evidências**.

- **CP73 — 2026-10-06:** consolida o Documento 165, **Especificação Científica e Funcional do Monitor de Evidências**; retomada na revisão de coerência científica e arquitetural antes de qualquer contrato de dados/migration.

- **CP74 — 2026-10-06:** registra revisão de coerência do **Monitor de Evidências** = PASS_WITH_ARCHITECTURAL_DECISIONS; retomada no **Contrato de Dados v0.1**, antes de qualquer migration.

- **CP75 — 2026-10-06:** consolida o **Contrato de Dados v0.1 do Monitor de Evidências**; autoriza migration 021 + fixture/testes antes de Projection Readiness.

- **CP76 — 2026-10-06:** registra **PASS técnico do contrato v0.1 do Monitor de Evidências**, migration 021, MON-T01–T33 e rebuild; retomada no **Projection Readiness Gate da EvidenceMonitorView**.

- **CP77 — 2026-10-06:** registra **Projection Readiness do Monitor = NOT_READY**, Documento 169; migration 022 reservada ao hardening antes da EvidenceMonitorView.

- **CP78 — 2026-10-06:** consolida a especificação do **Projection Readiness hardening** do Monitor; retomada na migration 022 + MONH-T01–T24.

- **CP79 — 2026-10-06:** registra **PASS técnico do Projection Readiness hardening** do Monitor, migration 022 + MONH-T01–T24; retomada no novo Projection Readiness Gate explícito.

- **CP80 — 2026-10-06:** registra **Projection Readiness do Monitor = READY**, Documento 172; autoriza migration 023 para EvidenceMonitorView 0.1.

- **CP81 — 2026-10-06:** registra **EvidenceMonitorView 0.1 = PASS**, migration 023 + MONV-T01–T19; retomada no contrato de renderização e Template Operacional do Monitor.

- **CP82 — 2026-10-06:** conclui a formalização do **Monitor de Evidências** na Fase 3; retomada no **Alerta de Evidência**, último produto da taxonomia.

- **CP83 — 2026-10-06:** fecha especificação científica/arquitetural do **Alerta de Evidência**; retomada no Contrato de Dados v0.1, sem iniciar Fase 4.

- **CP84 — 2026-10-06:** fecha o Contrato de Dados v0.1 do **Alerta de Evidência**; autoriza migration 024 + fixtures/testes, sem iniciar Fase 4.

- **CP85 — 2026-10-06:** registra PASS técnico do contrato do Alerta e **Projection Readiness NOT_READY**; retomada na migration 025 de hardening.

- **CP86 — 2026-10-06:** registra **Projection Readiness do Alerta = READY**; autoriza migration 026 para EvidenceAlertView 0.1.

- **CP87 — 2026-10-06:** registra **EvidenceAlertView 0.1 = PASS**; retomada na camada de apresentação e fechamento da Fase 3.

- **CP88 — 2026-10-06:** encerra formalmente a **Fase 3 — Produtos do Observatório**; 9/9 produtos formalizados; `PHASE_3_COMPLETE / PHASE_4_NOT_STARTED`.
- **CP89 — 2026-10-06:** inicia formalmente a **Fase 4 — Protocolo de Atualização**; Documentos 05–06; arquitetura conceitual = **PASS_WITH_ARCHITECTURAL_DECISIONS**; retomada no Contrato de Dados v0.1.
- **CP90 — 2026-10-07:** valida tecnicamente o contrato transversal de atualização v0.1; migration 027 + F4-UP-T01–T63 + idempotência + rebuild = PASS; retomada em perfis de risco para cadence/thresholds/SLA/prioridade.
- **CP91 — 2026-10-07:** consolida perfis de risco e política temporal da Fase 4; Documentos 16–19 = PASS_WITH_ARCHITECTURAL_DECISIONS; próximo passo = arquitetura transversal de SLA.
- **CP92 — 2026-10-07:** reconcilia CP91, corrige alinhamento de continuidade e formaliza pausa obrigatória após cada checkpoint; retomada: arquitetura transversal de SLA.
- **CP93 — 2026-10-07:** arquitetura transversal de SLA = PASS_WITH_ARCHITECTURAL_DECISIONS; migration 028 segue não autorizada; retomada em prioridade/escalation.
- **CP94 — 2026-10-07:** auditoria retrospectiva e hardening corretivo da Fase 4 = CLOSED_PASS; migration 028 corretiva + P01–P63 PASS; retomada: prioridade/escalation.
- **CP95 — 2026-10-07:** arquitetura transversal de prioridade/escalation = PASS_WITH_ARCHITECTURAL_DECISIONS; retomada: contrato de dados integrado do plano operacional da Fase 4, ainda sem migration.
- **CP96 — 2026-10-07:** contrato operacional integrado = PASS_WITH_ARCHITECTURAL_DECISIONS; migration 029 autorizada em escopo estrito e ainda não implementada; retomada: implementação + F4-OC-T01–T72 + S5.
- **CP97 — 2026-10-07:** migration 029 e controle operacional integrado = TECHNICALLY_VALIDATED; F4-OC-T01–T72 PASS; próximo bloco da Fase 4 ainda não selecionado.
- **CP98 — 2026-10-07:** contrato físico UpdateRiskProfile = PASS_WITH_ARCHITECTURAL_DECISIONS; migration 030 autorizada em escopo estrito e ainda não implementada; retomada: implementação + F4-RP-T01–T87 + S5.
- **CP99 — 2026-10-07:** migration 030 e UpdateRiskProfile físico = TECHNICALLY_VALIDATED; F4-RP-T01–T87 PASS; próxima dívida da Fase 4 ainda não selecionada.
- **CP100 — 2026-10-07:** arquitetura transversal de propagation/re-baselining = PASS_WITH_ARCHITECTURAL_DECISIONS; contrato físico autorizado apenas para especificação; migration/M3 não autorizados.
- **CP101 — 2026-10-07:** contrato físico de propagation/re-baselining = PASS_WITH_ARCHITECTURAL_DECISIONS; migration 031 autorizada em escopo estrito; implementação ainda não iniciada.
- **CP102 — 2026-10-07:** migration 031 e propagation/re-baselining físico = TECHNICALLY_VALIDATED; F4-PRB-T01–T145/idempotência/rebuild/regressões PASS; próxima dívida da Fase 4 ainda não selecionada.
- **CP103 — 2026-10-07:** próximo bloco da Fase 4 selecionado como calibração temporal; bloco ainda não iniciado; modo alto recomendado antes da metodologia.
- **CP104 — 2026-10-07:** metodologia de calibração temporal = PASS_WITH_ARCHITECTURAL_DECISIONS; pré-requisitos físicos autorizados apenas para especificação; nenhum valor normativo/migration 032 autorizado.
- **CP105 — 2026-10-07:** contrato físico de calibração temporal = PASS_WITH_ARCHITECTURAL_DECISIONS; migration 032 autorizada apenas em escopo estrito de infraestrutura; valores normativos continuam não autorizados.
- **CP106 — 2026-10-07:** migration 032 implementada e tecnicamente validada; F4-TCAL-PH-T01–T230, idempotência 032, rebuild-through-032 e S5 canônico = PASS; valores normativos permanecem não autorizados.
- **CP107 — 2026-10-07:** trilha de calibração temporal continua, mas calibração normativa real permanece bloqueada até Evidence Readiness real; próximo sub-bloco = TEMPORAL_CALIBRATION_EVIDENCE_READINESS.
- **CP108 — 2026-10-07:** protocolo de Evidence Readiness temporal endurecido e aprovado em gate adversarial; primeiro readiness assessment real autorizado sob protocolo, sem valores normativos.
- **CP109 — 2026-10-07:** primeiro Evidence Readiness Assessment real executado no N1-01/cadence; resultado INSUFFICIENT_EVIDENCE; Calibration Dossier e valores normativos permanecem não autorizados.

- **CP110 — 2026-10-07:** reconcilia a caracterização do N2 no Documento 48, preserva o resultado do primeiro readiness N1-01 e seleciona N2/dCBT-I A2/published como segundo Evidence Readiness Assessment real; execução ainda pendente.

- **CP111 — 2026-10-07:** consolida o segundo Evidence Readiness Assessment real no N2/dCBT-I, confirma `INSUFFICIENT_EVIDENCE`, identifica blockers temporais recorrentes em N1/N2 e retoma na decisão entre plano transversal reutilizável e plano target-specific de aquisição temporal não normativa.

- **CP112 — 2026-10-07:** fecha a arquitetura de aquisição de evidência temporal não normativa em PASS_WITH_ARCHITECTURAL_DECISIONS; adota protocolo transversal reutilizável + instância target-specific e retoma na seleção/especificação do primeiro piloto, ainda sem execução real.

- **CP113 — 2026-10-07:** seleciona N2/dCBT-I para a TOPI-N2-DCBTI-01, fecha a especificação e o gate target-specific em PASS_FOR_AUTHORITY_REQUEST_ONLY e aguarda decisão explícita do Documento 56 para executar somente a Phase A.

- **CP114 — 2026-10-07:** registra a approval explícita da Phase A e conclui a characterization da TOPI-N2-DCBTI-01; PubMed e ClinicalTrials.gov ficam aptos para desenho de Phase B com controles, BVS/LILACS permanece parcial, measurement schedule não selecionada e Phase B não autorizada.

- **CP115 — 2026-10-07:** fecha o Plan Amendment v0.2 da TOPI-N2-DCBTI-01; inclui PubMed e ClinicalTrials.gov como candidates da Phase B, mantém BVS/LILACS como deferred source debt e confirma lacuna física que exige specification de event layer não normativo antes de schedule, authority ou migration.

- **CP116 — 2026-10-08:** fecha em PASS_WITH_ARCHITECTURAL_DECISIONS o contrato físico v0.1 de aquisição temporal não normativa; migration 033 torna-se elegível para decisão separada, ainda não autorizada, sem schedule numérico ou Phase B.

- **CP117 — 2026-10-08:** autoriza a implementação infrastructure-only da migration 033, define master + fragments, synthetic tests, integração no validate-s5 e zero-real-seed; SQL ainda não implementado.

- **CP118 — 2026-10-08:** registra a implementação parcial da migration 033 e bloqueia o coding antes de 033d/033e por uma decisão de schema sobre como persistir/validar o finite frozen opportunity set; requer retomada em modo alto.

- **CP119 — 2026-10-08:** resolve o blocker do frozen opportunity set usando measurement_schedule_payload como snapshot canônico, Artifact como provenance-only e materialização de Opportunities em draft; autoriza retomada da migration 033 em modo médio.

- **CP120 — 2026-10-08:** promove tecnicamente a migration 033 como infraestrutura não normativa após TNO-T01–T100, idempotência, regressões e rebuild PASS; TOPI real, schedule real e Phase B continuam não autorizados.

- **CP121 — 2026-10-08:** fecha o desenho experimental finito da Phase B da TOPI-N2-DCBTI-01 e abre somente o gate explícito de authority para preparation; nenhum probe, materialização real ou measurement autorizado.

- **CP122 — 2026-10-08:** registra preparation PASS da TOPI-N2-DCBTI-01, B1 fisicamente congelado em draft e abre exclusivamente o Documento 75 para decisão explícita de Phase B execution authority; zero MeasurementEvent.

- **CP123 — 2026-10-08:** valida a authority operacional do exact Epoch B1, promove o estado `authorized_non_normative`, adiciona hardening de cronologia via migration 034 e preserva zero MeasurementEvent até a janela de ativação em 2026-10-19.

- **CP124 — 2026-10-08:** valida o activation preflight determinístico do B1; estado atual WAIT antes da janela, PASS apenas entre 08:00 e 09:00 -03 em 19/10 e FAIL/EXPIRED_NOT_EXECUTED a partir da primeira Opportunity; zero mutação.

- **CP125 — 2026-10-08:** contrato do primeiro measurement real especificado; FM-T01–T24 planejados; retomada na implementação sintética em modo médio.

- **CP126 — 2026-10-08:** hardening da semântica do primeiro measurement definido; migration 036 requerida; implementação pendente em modo médio.

- **CP127 — 2026-10-08:** migration 036 + FM-T01–T24 validados; B1 intacto; próximo ato irreversível continua na janela de 19/10.

- **CP128 — 2026-10-08:** pre-execution readiness PASS; retenção S5 estendida a 60 dias; aguardar janela de 19/10.

- **CP129 — 2026-10-08:** ClinicalTrials.gov exact request freeze defect identificado; B1 activation bloqueada; corrective preparation authority requerida para replacement B1R1.

- **CP130 — 2026-10-08:** corrective preparation B1R1 PASS; B1 invalidated sem execução; B1R1 draft frozen; Documento 85 aguarda execution authority explícita.

- **CP131 — 2026-10-08:** B1R1 execution authority APPROVED e validada; B1R1 authorized_non_normative; activation ainda pendente da janela de 19/10.

- **CP132 — 2026-10-08:** runbook operacional das medições reais do B1R1 concluído; activation continua pendente da janela de 19/10.

- **CP133 — 2026-10-08:** protocolo de review/encerramento do B1R1 pré-especificado; review ainda não iniciado; activation segue pendente de 19/10.

- **CP134 — 2026-10-08:** decision tables de contingência do B1R1 pré-especificadas; activation permanece pendente de 19/10.

- **CP135 — 2026-10-08:** runbook de live activation do B1R1 concluído; Documento 91 substitui operacionalmente o Documento 77; activation segue pendente de 19/10.

- **CP136 — 2026-10-08:** pacote operacional do dia 19 validado; live preflight capture read-only provado sem mutação; activation segue pendente.

- **CP137 — 2026-10-08:** templates de activation/pós-activation e capture read-only validados; nenhum dado factual antecipado.

- **CP138 — 2026-10-09:** pacote da primeira measurement PubMed pronto; precheck read-only validado; nenhuma query real executada.

- **CP139 — 2026-10-09:** pacote da primeira measurement ClinicalTrials.gov pronto; precheck read-only validado; nenhuma query real executada.

- **CP140 — 2026-10-09:** template de persistência e post-readout das primeiras measurements pronto; run 240 canônico; nenhuma measurement real executada.

- **CP141 — 2026-10-09:** pacote das Opportunities subsequentes do B1R1 pronto; matriz read-only das 12 Opportunities validada; nenhuma execução real.

- **CP142 — 2026-10-09:** audit pré-19/10 validado; preparação pronta, activation window ainda WAIT; nenhuma execução factual.
- **CP143 — 2026-10-09:** desenho não normativo do harness integrado sintético dual-source pré-19/10 definido no Documento 99; implementação e CI ainda não iniciadas; B1R1 factual intocado, pausa preservada.
- **CP144 — 2026-10-09:** harness integrado sintético dual-source validado (ISE-T01–T24, run 245, rollback PASS), Documento 100; nenhum evento factual B1R1, pausa preservada.
- **CP145 — 2026-10-09:** definido em modo alto o escopo de validadores offline sintéticos de PubMed/ClinicalTrials.gov (Documento 101), sem implementação ou CI ainda; frozen artifacts e B1R1 preservados; pausa obrigatória.
- **CP146 — 2026-10-09:** validadores offline sintéticos PubMed/ClinicalTrials.gov concluídos; 34/34 PASS na run 248, Documento 102; B1R1 factual inalterado, pausa preservada.
- **CP147 — 2026-10-09:** hardening da identidade dos artefatos e proveniência das fixtures offline validado (44/44 PASS, run 252), Documento 103; B1R1 não ativado; pausa mantida.
- **CP148 — 2026-10-19:** impedimento factual B1R1: ausência declarada de PostgreSQL operacional persistente; live preflight não executado; Documento 104 e gate arquitetural de infraestrutura antes de novo experimento.
- **CP149 — 2026-10-19:** arquitetura condicional de PostgreSQL gerenciado persistente + object storage e gates ODB-01–ODB-12 (Documento 105); fornecedor, custos e deployment pendentes; B1R1 não ativado.
- **CP150 — 2026-10-19:** política free-first e candidato Neon Free condicionados (Documento 106); backup independente e owner approval pendentes, sem provisionamento nem B1R1 factual.
- **CP151 — 2026-10-19:** pacote de autorização do sandbox Neon Free, região SP e backup independente (Documento 107); correção de status Object Storage GA/indisponibilidade regional; sem provisionamento nem ativação factual.
- **CP152 — 2026-10-19:** owner aprovou explicitamente sandbox Neon Free sintético em São Paulo; Documento 108 e script read-only preparados; Neon não conectado, provisionamento pendente.
- **CP153 — 2026-10-19:** Neon Free `oes-sandbox` São Paulo acessível; PostgreSQL 18.6 e SELECT factual read-only PASS; Documento 109; zero mutation, backup/ODB pendentes.
- **CP154 — 2026-10-19:** inventário Neon Free SELECT-only PASS, banco de aplicação vazio, role admin-capable; janela B1R1 expirada sem execução (Documento 110); próximas migrações apenas em preparação.
- **CP155 — 2026-10-19:** mapa de 36 migrations e 14 fragmentos, gate de branch sintética Neon, nenhuma mutation; Documento 111.


## 2026-10-19 — Revisão estática das migrations e pacote de autorização Neon (Documento 112 / CP156)

- Freshness Gate de CP155 confirmou HEAD `097d35b7fc38f81396285798cf314def9bd81aed` idêntico à `main` de entrada;
- lidos 36 arquivos de entrada e 14 fragmentos em GitHub; verificação estática não equivale a deploy ou validação de execução;
- Documento 112 identifica DML estrutural 031a/032a, riscos transacionais 031–036, trigger 034, lacunas de ledger, hashes de bytes, controle de privilégio/TLS e verificação financeira;
- autorização `create-branch-only` preparada, **não concedida**, migrations sujeitas a segundo gate;
- API read-only confirma apenas branch default Neon; nenhuma branch, role, migration, schema, backup independente ou operação factual criada;
- B1R1 permanece EXPIRED_NOT_EXECUTED; Fase 5 não iniciada;
- checkpoint `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP156.md`; próximo bloco: pré-gate sintético `psql`/ledger e verificação de quotas, sempre sem mutações Neon sem autorização; pausa obrigatória.

## 2026-10-19 — Pré-gate offline de migrations Neon, ledger lógico e quotas (Documento 113 / CP157)

- Freshness Gate CP156/HEAD `cd7855c1fa366716569e35acbd5f81337b866caa` = identical;
- criados `scripts/oes_neon_migration_preflight.py` e `tests/test_oes_neon_migration_preflight.py`; 7/7 unit tests locais puramente sintéticos OK; pin HEAD, 36 arquivos e 14 includes, hashes SHA-256 preparados para checkout GitHub integral futuro;
- testes locais não constituem SQL execution, CI run, banco PostgreSQL 18 nem hash do inventário real; cliente `psql` ainda não disponível;
- Documento 113 define proposta de ledger lógico e fail-closed para estado ambíguo; não cria tabela `ops.schema_migration` nem runner executável;
- Neon API read-only confirmou projeto Free `free_v3`, dez branches permitidas e única default; billing/consumo do titular pendentes;
- nenhuma branch, role, schema, migration, backup, fixture factual ou mudança de Epoch; B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada;
- checkpoint `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP157.md`; próximo bloco: prova em checkout integral + preparação synthetic-only PostgreSQL 18/ledger, após novo `Prossiga`; nenhuma mutation Neon automática.

## 2026-10-19 — Inventário offline CI preparado / bloqueio PG18 (Documento 114 / CP158)

- CP157 Freshness Gate `3ecb187d04edc75a9b957bef5c252d746607d76e` = identical;
- workflow `.github/workflows/f4-neon-offline-preflight.yml` publicado, limitado a checkout read-only, teste Python sintético, inventário de arquivos e artifact de hash;
- testes sintéticos locais 7/7 OK, mas nenhum run CI/log/artifact comprovado; digest SHA-256 real 50 SQL ainda pendente;
- checkout local GitHub bloqueado por DNS, sem `psql` ou PostgreSQL 18 para prova de runner/ledger;
- Documento 114 e checkpoint `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP158.md` publicados;
- nenhuma mutação Neon, branch, role, schema, ledger, migration, uso científico factual ou despesa; B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada;
- próximo bloco condicionado a novo `Prossiga`: verificar run CI e artifact, depois reavaliar ensaio PG18 sintético. Pausa obrigatória.

## 2026-10-19 — Tentativa de verificação do run CI offline (Documento 115 / CP159)

- Freshness Gate CP158 = identical (`94175cafebd9d960d4cb5341090f02cff4ae146e`);
- workflow de inventário offline publicado, mas sem `run_id`, jobs, logs, artifact ou SHA-256 reais disponíveis neste contexto; resultado desconhecido, não declarar CI PASS;
- Documento 115 documenta o limite de descoberta de runs e critérios para confirmação factual;
- não executado PostgreSQL 18 ou ledger; nenhuma mutação Neon, criação de branch, migrations ou dados factuais;
- B1R1 EXPIRED_NOT_EXECUTED e Fase 5 não iniciada;
- novo checkpoint `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP159.md`, com pausa obrigatória até novo `Prossiga`.

## 2026-10-19 — Confirmação de prova CI estática do inventário (Documento 116 / CP160)

- Run `39256905894`, job `inventory` success; 7 testes unitários sintéticos OK, 36 migrations e 14 fragments inventariados para commit `55ef8051054652b3823de743293524f317a33ec6`;
- artifact `12186719617` recuperado, SHA-256 de inventory.json verificado; digest agregado `228583f1cffc9774829b94eb0747537a3939ecf5334034f66bca990576c11ae6`;
- BRG-04 STATIC_CI_VERIFIED somente no commit da prova, não cobre runtime psql ou PostgreSQL 18;
- Documento 116 / `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP160.md`; nenhum write Neon, branch/schema/ledger/migration criado, B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada;
- próximo bloco: ensaio PG18/psql sintético isolado e desenho de controles ledger. Pausa obrigatória.

## 2026-10-19 — Workflow PG18 sintético preparado (Documento 117 / CP161)

- Freshness Gate CP160 `255663e154067ecca3f5073ec96ad69d084f4e6b` = identical;
- `.github/workflows/f4-neon-pg18-schema-rehearsal.yml` criado: PostgreSQL 18 descartável na CI, sequência 36 migrations + 14 fragments, inventário de hashes e logs de cada operação;
- nenhum run PG18 comprovado; Documento 117 mantém BRG-05/06/07 pendentes e registra ausência de Neon writes;
- CP161 em `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP161.md`; B1R1 expirado sem execução, Fase 5 não iniciada;
- próximo bloco: obter e auditar run PG18 sintético, após novo `Prossiga`; pausa obrigatória.


## 2026-10-19 — Auto-trigger da CI sintética PG18 (Documento 118 / CP162)

- Owner aprovou execução automática somente da CI sintética; workflow PG18 agora responde a push na main que altere seu próprio arquivo;
- commit de configuração `0f56b7f69bc5e3abba0fdb235d88cd3ac1e619e5`;
- ausência de confirmação do run ou de artifacts; não declarar PASS PostgreSQL 18;
- Documento 118 e CP162 registrados; nenhuma mutação Neon, B1R1 expirado sem execução e Fase 5 não iniciada; pausa obrigatória.


## 2026-10-19 — Ensaio PG18 sintético comprovado (Documento 119 / CP163)

- run `39261597847`, job PG18 `118090362879` success, PostgreSQL 18.6/psql 16.15, 36 migrations PASS com 14 includes e artifact `12190502582` no commit `0f56b7f69bc5e3abba0fdb235d88cd3ac1e619e5`;
- digest `228583f1cffc9774829b94eb0747537a3939ecf5334034f66bca990576c11ae6`, BRG-05 verificado apenas no ensaio sintético;
- Documento 119 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP163.md`; ledger não criado, nenhuma mutação Neon, B1R1 expirado e Fase 5 não iniciada;
- próximo bloco: ledger/locks/recovery PG18 sintético, modo alto recomendado; STOP.

## 2026-10-19 — Ledger de falhas e locks em PG18 sintético (Documento 120 / CP164)

- Freshness Gate CP163 idêntico a `4a2d9d2e60c2b86ca789944dd69a343c8fb4ee01`;
- fixture, harness e workflow PG18 CI criados para falha transacional, commit-gap, intenção durável, drift/retry e advisory lock; run `39263916981` job `118098438290` 17/17 PASS no commit `2acabe21102774bae5ce86d15858dc434e905bf5`;
- artifact `12191953694` SHA-256 ZIP `6eefdb6ed5986330b05cc03cda2e53abff8a3ca46a17fea12fbe475ddc81622f`;
- Documento 120 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP164.md` preservam prova limitada: ledger/runner operacional, guardião de lock contínuo e recovery NÃO implementados;
- nenhuma mutação Neon, B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada; próximo bloco: teste de exclusão sob guardião contínuo PG18 sintético, modo alto, após novo `Prossiga`; STOP.

## 2026-10-19 — Guardião de sessão PG18, falhas preservadas e contraprova (Documento 121 / CP165)

- Freshness Gate CP164 idêntico ao HEAD `2ad4da0fbd725273ed253d88fd3ccc29ed2a2ff8`;
- runs PG18 sintéticos `39266423818` e `39266711331` FAILED: lock com query ativa e newline do stdin; run corrigido `39266780706` SUCCESS, 15/15 PASS, SHA testado `064d970ddbc1e4a4830a44472074eaec5734698b`;
- PostgreSQL 18.6, psql 16.15, artifact `12193207877` verificado por ZIP SHA-256 `867f2189872cbdd3accf12851f6d4d1843a63bbea7b1a5bf4e7f7c62a39f6175`;
- prova importante: lock de sessão ociosa mantido durante dois subprocessos, mas SQL em voo pode commitar após matar guardião; intenção persistente bloqueia retry e exige reconciliação;
- Documento 121 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP165.md` preservam proibições: não criar Neon branch, role, schema, ledger ou migrations, B1R1 EXPIRED_NOT_EXECUTED e Fase 5 não iniciada;
- próximo bloco em modo alto: supervisor com detecção de perda do guardião, encerramento de subprocessos e reconciliação em PG18 somente sintético, após novo `Prossiga`; STOP.

## 2026-10-19 — Supervisor PG18 sintético e prova CI pendente (Documento 122 / CP166)

- Freshness Gate CP165/main idêntico ao SHA `2ebd3a56da271a4d98859d6b0e5c9db5c40a8ea3`, modo alto;
- criados `scripts/oes_pg18_supervisor_synthetic_test.py`, `tests/fixtures/f4-supervisor-synthetic/postconditions.json` e workflow `.github/workflows/f4-pg18-supervisor-synthetic.yml` com PostgreSQL 18 descartável;
- testes visam claim atômico concorrente, guardião de lock, cancelamento sob perda do guardião e conferência conservadora de pós-condições; nenhum recurso Neon;
- GitHub run automático `39278420804` no commit `7bba5cbd3a5c1cf9d628049b2b00643f8d21b226` continuava `queued`; não há prova de execução/sucesso/falha, nem artifact;
- Documento 122 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP166.md` preservam BRG-06/07 não operacionais, proibição de SQL Neon, B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada;
- próximo bloco após `Prossiga`: verificar run 39278420804, jobs/logs/artifacts, corrigir falhas prospectivamente se observadas. STOP.


## 2026-10-19 — Prova de supervisor PG18 sintético (Documento 123 / CP167)

- Freshness Gate CP166/main = identical, HEAD `ab9e7ff7ab64ab8125e073f3f5764ab5257526d6`;
- run `39278420804`, commit `7bba5cbd3a5c1cf9d628049b2b00643f8d21b226`; artifact `12199766445` e logs verificados com 25/25 controles PASS, PG18.6/psql16.15, digest ZIP `57dc8e2ba0af83bbfb352735989e48e965cdeafc7111e0725c5a795abadfea9e`;
- metadados REST de run/job evoluíram de `queued` para `in_progress`, mantendo `conclusion=null` na última verificação, apesar de logs e artifact; conclusão administrativa ainda não certificada;
- Documento 123 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP167.md` preservam escopo sintético, BRG-06/07 ainda sem liberação operacional, nenhuma alteração Neon;
- B1R1 EXPIRED_NOT_EXECUTED e Fase 5 não iniciada; próximo checkpoint após `Prossiga` em modo alto para análise de fencing e catálogo de pós-condições, STOP.


## 2026-10-19 — Catálogo fail-closed das 36 migrations e política proposta (Doc 124 / CP168)

- Freshness Gate CP167/main idêntico ao HEAD `0d884ab84e449398ec0367a08364cfde1e5cb8f8`; run supervisor anterior `39278420804` agora `completed/success`;
- Documento 124 distingue lock cooperativo de fencing real e propõe supervisão/reconciliação por migration, **sem implantar ou aprovar política normativa**;
- catálogo `database/f4-reconciliation-postconditions-draft.json` com 36 entradas UNREVIEWED e zero pós-condições; linter offline, 11 unit tests sintéticos OK na CI run `39282514522`; artifact `12201766282` verificado por SHA ZIP `208b607dfd72d6ddde9710cef0da0fea093e562fd92a2e76d3e82a3e0f832e8b`;
- run da CI estática ainda sem conclusão administrativa comprovada; nenhuma migração executada pelo linter, nenhuma branch/ledger/role/SQL Neon, B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada;
- checkpoint `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP168.md`. Próximo bloco: mapear e revisar pós-condições de 031–036, modo alto; STOP.


## 2026-10-19 — Fontes 031–036 revisadas estaticamente, candidatas não validadas (Documento 125 / CP169)

- Freshness Gate CP168/main `d213a618ce6fa87c8008c8e5da30a3ff219048fa` = identical; run do catálogo anterior `39282514522` agora completed/success;
- scripts 031–036 com 14 fragmentos e candidatos de pós-condições documentados em `docs/governance/reconciliation/f4-031-036-source-candidates.json` sem alterar catálogo principal;
- run `39297500185`, job `118213715729` completed/success, 8 testes sintéticos OK, 20 fontes analisadas, artifact `12209110983`, hash ZIP `ff1c7b237c5b5c1246b60bdb2f3cae19073acb88e5b793b254559169873551f1`;
- Documento 125 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP169.md`; **36/36 migrations UNREVIEWED e 0 pós-condições validadas**. BRG-06/07 operacionais pendentes;
- nenhum Neon write, branch, ledger ou migration; B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada; próximo checkpoint sob `Prossiga`: ensaio PG18 descartável de pré/pós-condições/falhas, modo alto. STOP.

## 2026-10-19 — Ensaio PG18 sintético de rollback e parcialidade 031–036 (Documento 126 / CP170)

- Freshness Gate CP169/head `f928807e76b74dc32b65fe3a707c72232c721c55` = identical;
- nova CI PG18 descartável executou 001–030, aplicou 031–036 e provocou falhas em clones, preservando original e sem conexão Neon;
- primeiro run `39349451906` falhou por erro no comparador que supunha `contract_epoch` antes de 031; foi corrigido, sem alterar SQL histórico;
- run `39349564581`, job `118390284507`, completed/success em `46af0a575e30d640dedd97edf84315ebc5f6f310`, 29/29 controles PASS, artifact `12233090040`, ZIP SHA-256 `6aea06318fb097c66066a75e13b8e03ae23ff52c6c7cf07a9bfffb9009431a3e`;
- 031–033 com rollback estrutural observado, 034/036 com trigger ausente sob replay negativo interrompido e 035 com primeira função instalada/segunda ausente; zero pós-condições validadas ou promoção automática;
- Documento 126 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP170.md`; grandfathering 032 com registros preexistentes permanece não testado;
- nenhuma branch/SQL/role/ledger Neon, B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada; próximo bloco grandfathering 032 em PG18 sintético, modo alto, STOP.


## 2026-10-19 — Grandfathering 032 sintético comprovado (Documento 127 / CP171)

- Freshness Gate CP170 `238b2a11cf26c94958e075ad852575419958b38e` = identical; modo alto;
- PostgreSQL 18 descartável com três registros preexistentes respeitando FK/constraints/triggers, cenário de instalação 032, rollback induzido e marker estrutural negativo;
- run `39350571819` job `118393517271`, completed/success no commit `a060f7055063bf83ce8e880193b08f9c941e46f3`, 19/19 PASS, artifact `12233056788`, ZIP SHA-256 `4191c4936b523b7ea9e2d7e176a14770b5daa6eb618dd6832a23f340b899b339`;
- Documento 127 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP171.md`; marcador do contrato sem grandfathering mapeado não comprova instalação completa;
- principal catálogo permanece 36 UNREVIEWED, 0 pós-condições aprovadas; nenhuma branch/SQL Neon, B1R1 EXPIRED_NOT_EXECUTED e Fase 5 não iniciada;
- próximo checkpoint após `Prossiga`: testes sintéticos de funções/triggers 034–036; modo alto, STOP.


## 2026-10-19 — Ensaio temporal 034–036 no PostgreSQL 18 sintético (Documento 128 / CP172)

- Freshness Gate CP171 `e8219a04ab322eb51d401ce37177e5f5e33b1cba` = identical; modo alto;
- fixture artificial e teste de chronology/preflight/primeira medição, sem Neon ou aprovação humana ficticiamente real;
- run inicial `39355352898` FAILED por reaproveitamento indevido de fixture pré-032; run corrigido `39355448709`, job `118409046787`, completed/success com 30/30 PASS no commit `d0c378a99b36f331bc1f5df627cd024448a421e1`;
- artifact `12235255740` ZIP SHA-256 `a9326e8d6d5aa3a2f282460ed3465be295767f6d2d513c4f2d1986523b8e2442`, conferido; Documento 128 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP172.md`;
- catálogo principal 36 UNREVIEWED, zero pós-condições aprovadas; ledger/runner operacionais não implantados, branch/schema/SQL Neon não iniciados, B1R1 expirado e Fase 5 não iniciada;
- próxima atividade sob `Prossiga`: cobertura negativa adicional 034–036 em PG18 descartável, modo alto; STOP.


## 2026-10-19 — Testes negativos temporais 034–036 no PG18 sintético (Documento 129 / CP173)

- Freshness Gate CP172/main = identical ao HEAD `f2f89ed65eff43ca38b482506c7106048b805aa4`;
- sete variantes em bancos descartáveis PG18; run `39356550539` job `118412553302`, completed/success, 27/27 verificações no commit `b5f0eb3c0b3d95b7e864c3fdbbfb05dfc7baf997`;
- artifact `12235317764`, SHA-256 ZIP `dec06e6b79afe9eb34902e804578eb10aa28fe04d19dab774f4dd6a3ae5fec34`; ausência/conflito de autoridade, conectividade bloqueada e oportunidades incompletas recusados;
- contraprova de desabilitação de triggers 034 e 036 por **superusuário do ambiente descartável**: registros inválidos confirmados persistem após reabilitação; não prova exploração por roles de produção;
- Documento 129 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP173.md` preservam 36 UNREVIEWED / 0 pós-condições aprovadas, BRG-03/06/07/08/09 pendentes; nenhum recurso/SQL Neon, B1R1 EXPIRED_NOT_EXECUTED e Fase 5 não iniciada;
- próximo bloco sob `Prossiga`: matriz de suficiência de evidências e risco de privilégio/DDL sem ativação de catálogos, modo alto, STOP.


## 2026-10-19 — Matriz provisória bloqueante 034–036 (Documento 130 / CP174)

- Freshness Gate CP173/main `9d39071800343151b917ea7d00862f12f8c00f4a` = identical, 0 drift;
- matriz em `docs/governance/reconciliation/f4-034-036-evidence-sufficiency-matrix-draft.json`: 3 migrations, **36 controles `NOT_COLLECTED`**, 0 pós-condições operacionais aprovadas, 0 revisões humanas e nenhum replay autorizado;
- run estático `39357315282`, job `118414984671`, `completed/success`, commit `bce4b359c5658ce94342b457cd79b06f3bab6b32`, **12/12 testes OK**, sem execução SQL; artifact `12235633344` SHA ZIP `6db9387eb7b10476d03ba5403f6b145510f4bbda699da8163b9459c8c7959537`;
- Documento 130 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP174.md` publicados; política 30 e catálogo principal 36 UNREVIEWED inalterados;
- BRG-03/06/07/08/09 pendentes, nenhum recurso/SQL Neon, B1R1 EXPIRED_NOT_EXECUTED e Fase 5 não iniciada;
- próximo `Prossiga` em modo alto: plano/teste PG18 descartável de privilégios mínimos, DDL audit e controles de trigger, sem liberação operacional. STOP.


## 2026-10-19 — Prova PG18 sintética de ACL e limite de DDL audit interno (Documento 131 / CP175)

- Freshness Gate CP174/main `8c8a54937f9ef1a697c309d4e7876dd473ff8a8c` = identical;
- runs `39358068414`, `39358143142` FAILED por comparações booleanas do harness; run corrigido `39358223730`, job `118417944949`, completed/success, **38/38 PASS** no SHA `b53897af4e12052c122f5ab1d1c879f1a32c52d1`;
- artifact `12236325916` ZIP SHA-256 `44107e32b45fcf7b4698572d736e38005370348d6465d3bd320c2544ec23a408`;
- roles artificiais sem privilégio de owner foram impedidas de desabilitar triggers 034/036, substituir funções ou criar no schema; superusuário CI alterou trigger e auditoria DDL transacional capturou duas alterações confirmadas, porém nenhuma linha durable externa;
- Documento 131 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP175.md`; BRG-03 Neon/TLS/segredos/log DDL externo pendentes; catálogos 36 UNREVIEWED/0 aprovado, BRG-06/07/08/09 pendentes;
- nenhuma mudança Neon, B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada; próxima atividade somente após `Prossiga`: projeto offline de roles e auditoria externa, modo alto, STOP.


## 2026-10-19 — Modelo-alvo de privilégio e auditoria externa ainda bloqueado (Documento 132 / CP176)

- Freshness Gate CP175/main `0d81a9eff96ba545075c4bfe9c5071414f45510c` identical, 0 drift;
- modelo documental `docs/governance/security/f4-target-roles-external-audit-draft.json` com 6 papéis, 12 controles não satisfeitos e 4 mecanismos de auditoria classificados; ownership e elevação de migrator requerem governança além de ACL;
- run estático `39361692980`, job `118429107779`, completed/success no SHA `fd75b3a41a1cdf9fe23ec1cb2626bb349efdd431`, 16/16 testes PASS; artifact `12236864111`, SHA ZIP `d91577ca76868f4612eda88a5a6cb7c9083d243f12afd5574b1490133a8e902c`;
- Documento 132 e `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP176.md`; nenhum banco acessado neste ensaio, nenhum serviço pago ou log externo habilitado, Neon intocado;
- catálogo principal 36 UNREVIEWED/0 pós-condições aprovadas; BRG-03/06/07/08/09 sem liberação, B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada;
- próximo checkpoint após `Prossiga`: PG18 descartável para LOGIN/SET ROLE/INHERIT, elevação e prova simulada de trilha fora de transação, modo alto, STOP.


## 2026-10-20 — LOGIN e ownership sob SET ROLE, recibos simulados fora de transação (Documento 133 / CP177)

- Freshness Gate CP176/main `1bed3de41ebc9dd5a670e867d38bc3c2e6825669` identical, 0 drift;
- run inicial `39404590522` FAILED por role owner sem USAGE de schema no fixture, corrigido prospectivamente;
- run PG18 descartável `39404695131`, job `118567684999`, completed/success em `39ad812f55fd7b79c70f80766f0a85c3e9ea713c`, **41/41 PASS**, artifact `12256624023` ZIP SHA `e40f13a2254d9e8d41e14b87b3c758f6e2f1a0200e1f35a3d96d6aee240c014f`;
- migrator com SET FALSE/INHERIT FALSE não escalou, enquanto login elevado com SET TRUE assumiu owner via SET ROLE e desabilitou/reabilitou guard 034 somente no CI;
- oito recibos encadeados fora da transação SQL mas **no próprio runner**, cinco adulterações simuladas detectadas, não constituindo auditoria externa independente;
- Documento 133 e `archive/handoffs/oes/OES_Continuidade_2026-10-20_CP177.md`, catálogo principal 36 UNREVIEWED / 0 aprovadas, BRG-03/06/07/08/09 pendentes, nenhum Neon nem serviço pago, B1R1 expirado e Fase 5 não iniciada;
- próximo `Prossiga`: testar ADMIN FALSE e membership indireta, simular falha de coleta/anchor adulterado, apenas PG18 descartável, modo alto, STOP.

- **CP178 — 2026-10-20:** ensaio PG18 descartável ADMIN FALSE, SET/INHERIT transitivo e audit receipt failure; 40/40 PASS; nenhum gate operacional promovido, Neon intocado. Retomada após novo Prossiga em arquitetura de contenção de owner e auditoria realmente independente.

- **CP179 — 2026-10-20:** Documento 135, reordenação proporcional das prioridades da Fase 4; D0 científico/funcional antes de provas PG18 redundantes, mantendo bloqueios de D1/D2. Nenhum Neon ou teste novo; retomar em inventário de suficiência científica/funcional. STOP.

- **CP180 — 2026-10-20:** Documento 136 inventaria 14 domínios científico-funcionais e 12 cenários candidatos de aceitação, identifica lacunas G1–G6 e mantém encerramento documental F4 NOT_READY; nenhum PostgreSQL/Neon novo. Próxima retomada: cenários integrados D0 sob novo Prossiga, sem Fase 5. STOP.

- **CP181 — 2026-10-20:** Documento 137 especifica e confronta AT-01–AT-12 (9 coerências condicionadas, 3 ressalvas), zero cenários end-to-end executados; encerramento F4 NOT_READY, Neon intocado. CP182 candidato somente após Prossiga: runbook e matriz de evidência manual/assistida D0. STOP.

- **CP182 — 2026-10-20:** Documento 138 publica runbook científico-funcional manual/assistido R0–R8, matriz AT-01–AT-12 sem execuções, e registra PILOT-01–09 para retomada futura PubMed/ClinicalTrials.gov; B1R1 permanece expirado, nenhum Neon/custo. Próximo candidato: matriz mínima de readiness do novo piloto D1, documentação apenas, requer Prossiga. STOP.

- **CP183 — 2026-10-20:** Documento 139 mapeia ODB-01–12 e gates condicionais G0–G5 para novo piloto factual PubMed/ClinicalTrials.gov, mantendo BRGs e B1R1 expirado. Modo médio documental, nenhum Neon ou gasto. Próximo CP184 candidato: pacote de decisão G0, somente após Prossiga. STOP.

- **CP184 — 2026-10-20:** Documento 140 prepara pacote G0 do piloto P-B para owner, com seis decisões ainda PENDING e sem autorizar risco/custo/Neon/epoch. Modo médio; alto antes de aprovação substantiva. CP185 candidato somente sob novo Prossiga. STOP.

- **CP185 — 2026-10-20:** Documento 141 escolhe um ato futuro único de baixo risco: verificação read-only pelo titular das quotas/condições de cobrança Neon Free, sem consulta/alteração do projeto nem autorização G0. Repetição PG18 diferida com blockers preservados. CP186 candidato somente após Prossiga. STOP.

- **CP186 — 2026-10-20:** Documento 142 registra leitura API Neon Free (plano free_v3 e contadores parciais), sem SQL ou mudanças. BRG-09 continua PENDING_OWNER_FINANCIAL_CONFIRMATION e G0-D5 PENDING. CP187 candidato somente após Prossiga. STOP.

- **CP187 — 2026-10-20:** Documento 143 registra owner responses sim/não/não/não sobre Free/pagos/cartão/avisos; API free_v3 corrobora plano. BRG-09 parcialmente documentado, não aprovado; G0-D5 ainda PENDING_OWNER. Sem Neon ou novos atos. CP188 candidato sob Prossiga. STOP.

- **CP188 — 2026-10-20:** Documento 144 consolida proposta G0-D1–D6 com evidências CP186/187, sem aprovar orçamento, Neon, nova coleta ou epoch. Próximo CP189 candidato: decisão objetiva owner sem repetir pacotes G0. STOP.

- **CP189 — 2026-10-20:** Documento 145 formaliza aprovação expressa PREPARE_G1_DOCUMENTARY_ONLY; nenhum Neon SQL/branch/role/migration, epoch, source query ou serviço pago autorizado. Próximo candidato CP190 G1-MIG estático somente após Prossiga. STOP.

- **CP190 — 2026-10-20:** Documento 146 inventaria cadeia canônica G1-MIG 36/36 com 14 SQL subordinados de wrappers 031–033 e relevância 033–036; nenhuma migration aprovada ou executada. Próximo candidato CP191 análise de closure. STOP.

- **CP191 — 2026-10-20:** Documento 147 mapeia 031–033, suas 14 inclusões e ligações de 033–036; closure 001–030 não provada, nenhuma instalação ou teste executado. Próximo candidato CP192 estático. STOP.

- **CP192 — 2026-10-20:** Documento 148 registra arestas confirmadas entre 031–036 e 001/002/027/029/030; outros produtores não conferidos, subset reduzido indeterminado, nenhum SQL/Neon/CI. CP193 candidato sob Prossiga. STOP.

- **CP193 — 2026-10-20:** Documento 149 resolve produtor de monitor_cycle na migration 021 e update_policy/update_signal/update_decision em 027; subset ainda indeterminado, nenhum Neon/SQL/CI. CP194 candidato só após Prossiga. STOP.

- **CP194 — 2026-10-20:** protocolo equilibrado de continuidade expressamente aprovado, agora no template canônico: 1 Prossiga/atividade interna, CP persistente normalmente após 3–5, gatilhos críticos antecipados e Freshness Gate na abertura/antes do commit. Sem mudança operacional. Próximo passo A1 sem commit automático. STOP.

- **CP195 — 2026-10-20:** Documento 150 consolida A1–A4 G1-MIG, baseline integral de 36 migrations recomendada somente como candidata; nenhuma execução/approval. Próximo bloco inicia A1 sob protocolo equilibrado. STOP.

- **CP196 — 2026-10-20:** Documento 151 consolida A1–A4 de BRG-06; shell do validate-s5 tem set -euo pipefail, sem teste de rollback ou aprovação de migrações. Novo bloco de pós-condições documentais somente após Prossiga. STOP.

- **CP197 — 2026-10-20:** Documento 152 consolida A1–A4; 031 com 15 tabelas, 22 definições de funções e 26 triggers previstos (9 dinâmicos); matriz de pós-condições proposta, sem aprovações. Próximo bloco 032 documental. STOP.

- **CP198 — 2026-10-20:** Documento 153 consolida A1–A4 pós-condições 032: 10 tabelas, 56 definições de funções, 23 triggers (quatro constraint diferíveis), sete colunas em tabelas anteriores. Só proposta, nenhuma migração aprovada. Próximo bloco 033 documental. STOP.

- **CP199 — 2026-10-20:** Documento 154 consolida quatro atividades internas de pós-condições da migration 033 (12 tabelas, 27 funções, 23 triggers, 2 views); lifecycle/autoridade/eventos ainda não validados. Próximo bloco começa na 034, sem autorização operacional. STOP.

- **CP200 — 2026-10-20:** Documento 155 consolida A1–A4 de 034–036: cronologia de ativação, preflight consultivo e primeira medição por fonte. Pós-condições somente propostas, BRG-06 bloqueado. Próximo bloco de lacunas transversais. STOP.

- **CP201 — 2026-10-20:** Documento 156 consolida lacunas 031–036, matriz candidata G1-E01–E06 e planejamento do BRG-06; bloqueios íntegros; próxima rastreabilidade documental. STOP.

- **CP202 — 2026-10-20:** Documento 157 consolida 46 IDs propostos de 031–036 e 12 detalhamentos candidatos; nenhum gate aprovado, novo bloco de critérios documentais 033/034/035. STOP.

- **CP203 — 2026-10-20:** Documento 158 consolida 12 cenários candidatos 033–035, oráculos e limites de concorrência; nenhum teste executado, gates inalterados. STOP.

- **CP204 — 2026-10-20:** Documento 159 consolida checklist auxiliar AUT-01–AUT-08 para V033-06/V035-03; sem novo gate ou autoridade, estado bloqueado. STOP.

- **CP205 — 2026-10-20:** Documento 160 consolida oito variantes C01–C04/T01–T04 e pacote documental de evidências; nenhuma execução ou autorização operacional. STOP.

- **CP206 — 2026-10-20:** Documento 161 registra alternativas C04/T03/T04 e decisões semânticas pendentes, sem seleção nem autorização operacional. STOP.

- **CP207 — 2026-10-20:** Documento 162 organiza contratos SEM-01–SEM-06 e revisão futura; nenhuma decisão semântica aprovada, nenhum parecer emitido. STOP.

- **CP208 — 2026-10-20:** Documento 163 organiza encaminhamento de revisão independente SEM-01–SEM-06 e lacunas REV-01–REV-09; sem parecer, gate novo ou decisão. STOP.

- **CP209 — 2026-10-20:** Documento 164 inventaria simplificação D0/D1/D2 proposta, sem seleção canônica nem autorização operacional. STOP.

- **CP210 — 2026-10-20:** aprovação expressa da prioridade documental D0/D1, D2 diferido (Documento 165); nenhum gate/ato operacional autorizado. STOP.

- **CP211 — 2026-10-20:** Documento 166 consolida roteiro demonstrativo D0: caso real N2 e Monitor M2 sintético, com limites e evidências; sem execução. STOP.

- **CP212 — 2026-10-20:** Documento 167 consolida versão editorial D0 e rastreabilidade para pesquisadores, sem divulgação ou execução. STOP.

- **CP213 — 2026-10-20:** Documento 168 consolida apresentação executiva D0 em duas páginas conceituais, sem envio externo. STOP.

- **CP214 — 2026-10-21:** Governança 169 formaliza prioridade D1, preservando Documento 165 histórico; arquitetura Python/PostgreSQL candidata e preferência expressa por nuvem/software gratuito. Sem execução, serviços pagos ou alteração de gates. Próximo D1-A3 documental sob `Prossiga`. STOP.

- **CP215 — 2026-10-21:** Documento 170 consolida atividades D1-A3–A5, auditoria estática do Monitor e proposta técnica T1–T4, sem execução nem aprovação operacional; próxima D1-A6 = solicitar autorização específica de T1, sob `Prossiga`. STOP.

- **CP216 — 2026-10-21:** Documento 171 consolida T1 sintético aprovado e publicado, 13 testes locais históricos PASS, matriz S1–S6 parcial e critérios de encerramento pendentes. Próximo: endurecer atomicidade/imutabilidade T1, sem T2/Neon/CI/cloud. STOP.

- **CP217 — 2026-10-21:** Documento 172 consolida incrementos T1 publicados (32 testes locais históricos PASS, não reexecutados nesta atividade), confirma sequência estratégica e autorização T1, identifica baseline sintético/documentação/evidência de encerramento pendentes. Próximo: baseline sintético sob `Prossiga`. STOP.

- **CP218 — 2026-10-21:** Documento 173 registra aprovação expressa de encerramento técnico restrito T1 (Python sintético local, 36 testes PASS, S1–S6), sem autorizar T2 ou alterar gates. Próximo: T2 documental, sujeito a `Prossiga`. STOP.

- **CP219 — 2026-10-21:** Documento 192 registra aprovação expressa T2-A1 limitada a Python local e Unit of Work em memória, sem execução nesta formalização; T1 mantido. Próximo: primeiro incremento em diretório separado sob `Prossiga`. STOP.

- **CP220 — 2026-10-21:** cinco comandos T2-A1 em memória; histórico 63 testes PASS. Documento 193 revisa riscos; T2-A1 não encerrado, T2-A2 não autorizado. Próximo: replay e atomicidade sob `Prossiga`. STOP.

- **CP221 — 2026-10-21:** Documento 196 formaliza a aprovação expressa de encerramento técnico restrito T2-A1 (Python/memória, 75 testes locais históricos PASS). T2-A2 continua não autorizado. Retomada: proposta T2-A2 somente documental. STOP.

- **CP222 — 2026-10-21:** Documento 197 consolida A1–A3 da especificação documental T2-A2 e revisão adversarial; nenhum PostgreSQL/SQL/Neon executado, T2-A2 não autorizado. Próximo: revisão documental final e pacote deliberativo, sob `Prossiga`. STOP.

- **CP223 — 2026-10-21:** Documento 198 consolida P1/P2-A somente leitura, P2-B documental e minuta P2-C1 não aprovada; evidência local a revalidar. T2-A2 permanece NOT_AUTHORIZED. Próximo pacote P2-C1 documental após `Prossiga`. STOP.

- **CP224 — 2026-10-21:** Documento 199: alternativas persistente A / temporária B, decisão pendente, P2-C1 não aprovado, T2-A2 não autorizado. Próximo: matriz documental A/B sob `Prossiga`. STOP.

- **CP225 — 2026-10-21:** Documento 200 registra novo projeto Neon Free sintético provisionado, sem SQL e sem autorização T2-A2; preflight de segurança/custo e decisão operacional pendentes. Próximo parecer documental sob `Prossiga`. STOP.

- **CP226–CP229 — 2026-10-21/22:** Neon sintético e role app restrita; runtime legado excessivamente privilegiado; N1-E3 confirmou TLS do cliente e observou SSL_FALSE no backend; T2-A2 não autorizado.
- **CP230 — 2026-10-22:** Documento 205 consolida A1–A3 documentais e F01–F07 REVISE, sem SQL/CI/GRANT/implementação; próxima atividade: fechamento documental dos achados sob Prossiga. STOP.

- **CP231 — 2026-10-22:** Documento 206 consolida F01–F07, L1–L4 e oráculos O-01–O-10, minuta A2-G1 não aprovada; somente documentação, sem SQL/Neon/CI/GRANT/implementação e T2-A2 NOT_AUTHORIZED. Próximo passo: avaliar deliberação documental expressa A2-G1, sem operações. STOP.

- **CP232 — 2026-10-22:** Documento 207 registra decisão expressa A2-G1 CONDITIONAL_DOCUMENTARY_DESIGN_APPROVED, somente referência arquitetural; T2-A2 NOT_AUTHORIZED; F01–F07 documentais, L1–L4 pendentes, O-01–O-10 não executados. Próximo Prossiga: preparação documental A2-G2, sem execução ou aprovação implícita. STOP.

- **CP233 — 2026-10-22:** Documento 208 reúne A1–A3 pós-CP232: protocolo D0/P1/P2/E para preflight A2-G2/P, PF-01–PF-10, achados PA-01–PA-08 e critérios AC-01–AC-10; REVISE_BEFORE_OPERATIONAL_AUTHORIZATION. P1/P2/E/T2-A2 não autorizados; A2-G1 apenas documental condicionalmente aprovado. Próximo Prossiga: avaliar suficiência de minuta documental P1 sem execução. STOP.

- **CP234 — 2026-10-22:** Documento 209 consolida A1–A3 pós-CP233: allowlist P1 restrita de três ferramentas de metadados, revisão R1–R4, condição financeira prévia; nenhuma aprovação P1/P2/E/T2-A2 ou acesso Neon. Próximo Prossiga: avaliação documental de suficiência da eventual decisão P1. STOP.

- **CP235 — 2026-10-22:** Documento 210 formaliza a simplificação proporcional da governança financeira para Neon Free, preservando proibição de serviços pagos e autorizações independentes; minuta P1 segue NOT_AUTHORIZED. Próxima atividade: avaliação final e eventual deliberação P1. STOP.

- **CP236 — 2026-10-22:** Documento 211 estabelece política transversal de uso proporcional dos planos gratuitos; contratação/upgrade/cartão/cobrança requer aprovação, não há limite universal de três consultas ou uma chamada. Permissões técnicas independentes preservadas; P1/P2/E/T2-A2 não autorizados. STOP.

- **CP237 — 2026-10-22:** Documento 212 registra aprovação expressa e execução Neon read-only de P1 com limitações, identidades, parâmetros e riscos observados. P2/E/T2-A2 não autorizados; próxima atividade documentação de P2, sem SQL. STOP.

- **CP238 — 2026-10-22:** Documento 213 registra autorização e execução SQL read-only P2, confirmação de namespace ausente e achados de privilégios/ACL; E e implementação T2-A2 continuam não autorizados. STOP.

- **CP239 — 2026-10-22:** Documento 214 registra aprovação e execução de A2-G2/E, criação de schema e três tabelas vazias em Neon, com pós-verificação estrutural PASS. A2-G3–G5 e T2-A2 não autorizados. STOP.

- **CP240 — 2026-10-22:** Documento 215 registra autorização e execução A2-G3 de cinco GRANTs mínimos, verificações de permissões efetivas por tabela/coluna, negativas de segurança e tabelas vazias; A2-G4/G5/T2-A2 ainda não autorizados. STOP.

- **CP241 — 2026-10-22:** Documento 216 consolida quatro atividades A1–A4 documentais e revisão adversarial RA-01–RA-10/RF-01–RF-05 do contrato candidato A2-G4; nenhuma implementação, SQL, Neon, CI, dado ou autorização operacional. A2-G4/G5/T2-A2 NOT_AUTHORIZED. Retomada somente em minuta documental de decisão A2-G4, sob novo Prossiga. STOP.

- **CP242 — 2026-10-22:** Documento 217 consolida minuta documental **não aprovada** A2-G4 para seis arquivos estáticos isolados, AA-01–AA-09/AF-01–AF-05, com AF-03 pendente de decisão explícita. Sem implementação, SQL, Neon, CI, testes ou ampliação de grants. A2-G4/G5/T2-A2 NOT_AUTHORIZED; próxima atividade somente documental de deliberação, sob novo Prossiga. STOP.

- **CP243 — 2026-10-22:** Documento 218 formaliza aprovação expressa apenas da implementação **estática** A2-G4 dos seis arquivos Python com Psycopg 3.3.6 como referência de API. Código não iniciado; sem SQL, Neon, CI, testes, drivers ou custos. A2-G5/runtime T2-A2 NOT_AUTHORIZED. Próximo Prossiga: uma atividade interna de código estático. STOP.

- **CP244 — 2026-10-22:** Documento 219 consolida seis atividades de código **somente em staging local** e duas revisões adversariais; SA-02 (rollback não confirmado com retry de 23505) continua bloqueador crítico e SA-05–SA-08/SA-10 pendentes. **Nenhum dos seis arquivos do adaptador foi publicado.** A2-G4 código estático aprovado, ainda não aceito/publicado; A2-G5/runtime NOT_AUTHORIZED. Próximo Prossiga: correção estática SA-02 sob novo Freshness Gate. STOP.

- **CP245 — 2026-10-22:** Documento 220 consolida A1–A6 pós-CP244, SA-02 mitigado só estaticamente, SA-06 parcialmente mitigado e SA-11 novo bloqueador de aceitação. Seis arquivos A2-G4 seguem somente em staging, não publicados no GitHub. A2-G5/T2-A2 operacional NOT_AUTHORIZED. Próximo Prossiga: correção estática SA-11 após verificação de staging e Freshness Gate. STOP.

- **CP246 — 2026-10-22:** Documento 221 consolida A1–A6 pós-CP245 e revisões/correções SA-11/SA-12/SA-06 somente estáticas. SA-11/12 mitigadas textualmente; SA-06 parcialmente mitigada e aberta; SA-05/07/08/10 abertas e SA-03 parcial. **Seis arquivos A2-G4 só em staging local, nenhum publicado**. A2-G5/runtime NOT_AUTHORIZED. Próximo Prossiga: triagem estática SA-05, sem testes, SQL/Neon nem ampliação de escopo. STOP.

- **CP247 — 2026-10-22:** Documento 222 consolida A1–A7 pós-CP246: fábrica `DedicatedConnectionFactory`, mitigação estática SA05-R1/R2/R3 e revisão independente de R3; SA-05 continua ABERTA/ALTA (exclusividade/identidade/configuração não comprovadas). SA-03 parcial; SA-06/07/08/10 abertas. Seis arquivos A2-G4 continuam somente em staging, **nenhum publicado**. A2-G5/T2-A2 operacional NOT_AUTHORIZED. Próximo `Prossiga`: triagem estática SA-07 JSONB, sem execução/SQL/Neon. STOP.

- **CP248 — 2026-10-22:** Documento 223 formaliza a preservação **segregada e não validada** dos seis arquivos A2-G4 na branch `preservation/oes-d1-t2-a2-g4-cp247-unvalidated`, commit `96f16ec908b3f0f28199d841c90da471aa9e0ce1`. Nenhum código do adaptador em `main`; não houve merge, testes, SQL, Neon ou promoção técnica. A2-G5/runtime NOT_AUTHORIZED. Próximo `Prossiga`: triagem estática SA-07 pelo commit preservado, com Freshness Gate. STOP.

- **CP249 — 2026-10-22:** Documento 224 consolida A1–A5 pós-CP248 e política estática SA-07 numérica/JSONB, sem coerção silenciosa e mantendo fingerprint T1. SA-07 ABERTA/MODERADA; sem testes. Branch de preservação `preservation/oes-d1-t2-a2-g4-cp247-unvalidated` inalterada, commit `96f16ec908b3f0f28199d841c90da471aa9e0ce1`. Código A2 não em `main`; A2-G5/runtime NOT_AUTHORIZED. Próximo `Prossiga`: triagem estática SA-08. STOP.

- **CP250 — 2026-10-22:** Documento 225 consolida A1–A5 pós-CP249, SA-08 recibos/idempotência/replay; sete invariantes I-01–I-07 e revisão adversarial. SA-08 ABERTA/ALTA, nenhuma alteração técnica ou PASS operacional. Branch de preservação `preservation/oes-d1-t2-a2-g4-cp247-unvalidated` intacta, commit `96f16ec908b3f0f28199d841c90da471aa9e0ce1`. A2-G5/runtime NOT_AUTHORIZED. Próximo `Prossiga`: triagem estática SA-10 SQLSTATE. STOP.

- **CP251 — 2026-10-22:** usuário aprovou reorientação proporcional, Documento 226: eliminar revisão adversarial repetitiva por risco, distinguir decisões/correções/testes reais de mera documentação. Próximo `Prossiga`: avaliação integrada única de pendências de A2-G4; substituir triagem isolada SA-10. Branch preservada intacta, A2-G5/runtime NOT_AUTHORIZED. STOP.

- **CP252 — 2026-10-22:** Documento 227 formaliza reescopo D1 aprovado: T1 e T2-A1 encerrados restritamente, A2-G4 suspenso/diferido sem aceitação; persistência durável reavaliada após definição da stack. D1 global NÃO encerrado; A2-G5/runtime NOT_AUTHORIZED. Branch de preservação intacta. Próximo `Prossiga`: inventário de entregas/lacunas do demonstrador sintético reescopado. STOP.
- **CP253 — 2026-10-23:** Documento 228 e handoff CP253 consolidam D1-R1/R2/R3 e a aprovação expressa do encerramento **exclusivamente do demonstrador sintético D1 reescopado**, `CLOSED_SYNTHETIC_IN_MEMORY_DEMONSTRATOR_ONLY`. T1/T2-A1 mantidos (36/75 PASS históricos), A2-G4 diferido/não aceito, branch preservada sem merge, riscos SA abertos/diferidos, sem testes novos ou promoção de gates. Próximo `Prossiga`: propor a prioridade do marco seguinte, sem iniciar execução. STOP.

- **CP254 — 2026-10-23:** Documento 229 e handoff CP254 consolidam aprovação documental D2-P0 e A1–A3: candidato N2 dCBT-I, escopo científico mínimo e parecer de viabilidade condicionada a autorização própria. D2-E1 é somente PROPOSED/NOT_AUTHORIZED; não houve consultas factuais, execução ou promoção de gates. Próximo `Prossiga`: proposta de autorização D2-E1 para decisão expressa. STOP.

- **CP255 — 2026-10-23:** Documento 230 e handoff CP255 registram D2-E1 parcialmente executado: PMIDs identificados individualmente, mas busca PubMed estruturada/contagem/export não verificadas; sem conclusão científica ou alteração da Ficha. ChatGPT Work excluído. Próximo Prossiga: avaliar procedimento de export nativo por navegador comum, sem executar por inferência. STOP.

- **CP256 — 2026-10-23:** Documento 231 e handoff CP256 consolidam Python NCBI E-utilities e run manual 39977371270 SUCCESS (11 testes PASS, quatro sementes, query estruturada count=1/um registro Shaffer PMID 42841437). PASS técnico de recuperação, não validação científica. Próximo Prossiga: delimitar para aprovação específica triagem/overlap; sem consulta ou mudança de gate automática. STOP.

- **CP257 — 2026-10-23:** Checkpoint preventivo de continuidade, sem mudar de conversa. Documentos 232/233 e handoff CP257 consolidam leitura de suplemento Shaffer, 10 estudos/12 contrastes e elegibilidade ainda parcial; ZIP original preservado na Biblioteca pessoal (`/OES/source-supplements/supplementary_material_zsag264.zip`, SHA-256 `d361ebf72e0b37c7d0bb0cb4adda0d61fac336e152e9371620278c419c8c7140`). Sem nova CI, novo dado factual, atualização de Ficha ou gate. Próximo Prossiga: preparar decisão focal de elegibilidade/aplicabilidade, sem executar appraisal por inferência. STOP.

- **CP258 — 2026-10-23:** Documento 234 registra triagem focada de cinco RCTs de Shaffer e overlap Hwang parcialmente incerto; Documento 235 contém pré-appraisal autorizado de RoB 2 por domínio para Zhou e Nazem no ISI pós, ambos com pelo menos algumas preocupações. N2, GRADE, assurance, currentness, ProductVersion e gates **não alterados**; sem atualização do corpus do produto por inferência. ZIP Shaffer na Biblioteca pessoal conforme CP257. Checkpoint proporcional preventivo, **conversa atual continua aberta**. Próximo Prossiga: deliberar benefício de adendo de rastreabilidade restrito aos documentos de produto, antes de autorização expressa para editá-los. STOP.

- **CP259 — 2026-10-23:** Documento 49 recebeu adendo autorizado Zhou/Nazem apenas para rastreabilidade; Documento 236 encerra documentalmente **somente D2-E3** após a reconciliação Shaffer, triagem focal e pré-appraisal sem revisão independente. **Nenhuma alteração** de Ficha N2, síntese, GRADE, currentness, assurance, ProductVersion ou gates. ZIP original na Biblioteca pessoal conforme CP257/258; Fase 4 NOT_READY e demais bloqueios preservados. Próximo `Prossiga`: decisão de prioridade para próximo avanço factual proporcional D2, sem novas buscas/CI/banco por inferência. Conversa permanece aberta. STOP.

- **CP260 — 2026-10-23:** Proprietário formalizou **encerramento metodológico-documental como marco determinante da Fase 4**, preservando gates técnicos futuros. Documento 237 define critérios `F4-C01–F4-C06`, parecer integrado e aprovação final específica; **fase não encerrada** apenas por esta decisão, operacional `NOT_READY`, Fase 5 `NOT_STARTED`. Handoff CP260, STATE e CHANGELOG consolidados. Próximo `Prossiga`: matriz de evidências e lacunas documentais, sem criar operação/pesquisa/CI por inferência. Conversa aberta. STOP.

- **CP261 — 2026-10-23:** decisão expressa do proprietário **“Minuta aprovada.”** efetivou o gate `F4-FINAL-GATE/PASS_DOCUMENTARY_ONLY`, registrado no Documento 240 com **C1–C6** do Documento 239. **Fase 4 `CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY`**; readiness operacional `NOT_READY`, M3 `BLOCKED`, Fase 5 `NOT_STARTED`. Sem A3/validação operacional ou alteração da Ficha N2, assurance, currentness, BRGs/SA, Neon/SQL/CI. Próximo `Prossiga`: proposta de prioridades pós-Fase 4, com decisão separada antes de executar. Conversa aberta. STOP.

- **CP262 — 2026-10-23:** proprietário autorizou primeira consulta pública ClinicalTrials.gov; ferramenta de abertura de URL não forneceu resposta HTTP/JSON da API. Documento 243 registra `STOP/INDETERMINATE`, sem NCT, `totalCount`, resultado clínico, atribuição de API indisponível, ou lookups NCT adicionais. Docs.241–242 preservam a prioridade/preflight; D2 continua parcial; Fase 4 `CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY`, Fase 5 `NOT_STARTED`. Próxima atividade apenas deliberação entre meio alternativo explicitamente autorizado, export oficial ou diferimento. Conversa aberta; STOP.

- **CP263 — 2026-10-23:** proprietário autorizou uma tentativa HTTP direta ClinicalTrials.gov; `curl GET` executado uma vez resultou **exit=6 — DNS do ambiente não resolveu o host**; HTTP de origem/JSON não observados. Documento 244 preserva parâmetros e stop sem confundir com falha do canal de abertura anterior Doc.243. Nenhuma NCT recuperada, sem retry, CI, Neon/SQL, modificação de Ficha ou serviço pago. Fase 4 `CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY`, D2 factual parcial, Fase 5 `NOT_STARTED`. Próximo `Prossiga`: deliberação proporcional por ambiente externo autorizado, export oficial ou diferimento. Conversa aberta; STOP.

- **CP264 — 2026-10-23:** proprietário **“Workflow aprovado.”** para um único GET ClinicalTrials.gov com GitHub Actions, e criado workflow `.github/workflows/d2-ctgov-single-public-get.yml`, commit `aaebd17b4246c2623c36954d8bedc01795eb4912`. **Dispatch não realizado:** conexão GitHub atual não expõe ação para iniciar workflow; Documento 246 registra `WORKFLOW_CREATED_DISPATCH_PENDING`, sem HTTP/JSON, sem NCT e sem resultado clínico. Próximo ato: um disparo manual `Run workflow` em `main` pelo proprietário e fornecer link do run; depois consultar logs, sem rerun. Fase 4 `CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY`, Fase 5 `NOT_STARTED`, D2 factual parcial, gates/controles inalterados. Conversa aberta. STOP.

- **CP265 — 2026-10-23:** usuário forneceu link da execução GitHub Actions `40021883998` do workflow CTgov aprovado; `workflow_dispatch` attempt=1, `completed/success`, HTTP 200, 20 NCTs de `totalCount=87` na consulta literal, token de próxima página presente; **`PARTIAL_FIRST_PAGE_ONLY`** e nenhum julgamento científico. Documento 247, STATE e CHANGELOG registram a evidência e preservam limitações; autorização de disparo consumida, sem rerun ou paginação. Fase 4 `CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY`, D2 global parcial, Fase 5 `NOT_STARTED`, Ficha e gates intactos. Próximo `Prossiga`: cruzamento documental dos 20 IDs com o inventário existente, sem GET adicional. Conversa aberta; STOP.

- **CP266 — 2026-10-23:** consolida cruzamento documental D2/Documento 248, primeiro vertical slice Django, B1 e UX-02 com runs de 8/8, 16/16 e 20/20 PASS; validação em navegador Django pendente não bloqueante somente ao protótipo. Fase 4 documental fechada, D2 parcial, Fase 5 não iniciada, gates inalterados. Próximo `Prossiga`: análise comparativa do próximo incremento substantivo; sem implementação por inferência. Conversa aberta. STOP.

- **CP267 — 2026-10-23:** consolida C1 catálogo (run 40048357640: 25/25 PASS) e C2 referências tipadas Study/Report (run 40049293022: 30/30 PASS), sem banco ou julgamentos novos. Navegador Django real pendente; readiness NOT_READY, Fase 5 NOT_STARTED, D2 parcial, gates intactos. Próximo `Prossiga`: decidir proporcionalmente próxima capacidade substantiva ou pausa no demonstrador, sem implementação automática. Conversa aberta; STOP.

- **CP268 — 2026-10-23:** análise de prontidão sem pesquisadores (Doc. 252), prioridade de estabilização aprovada, workflow manual de Chromium e Django real (run 40054002708: 9/9 PASS, artifact 12544582293); sem produção, ciência nova ou promoção de gates. Próximo `Prossiga`: avaliar finalidade concreta do demonstrador, sem implementação automática. Conversa aberta; STOP.
