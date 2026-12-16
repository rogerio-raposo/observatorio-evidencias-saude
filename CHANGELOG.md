## 2026-12-16 — Adoção operacional do ChatGPT Work

- Após a avaliação OES-WORK (T1–T15), o responsável aprovou o Work como ambiente preferencial de coordenação e execução assistida. A [estratégia ChatGPT–Codex–GitHub](docs/governance/OES_ESTRATEGIA_DESENVOLVIMENTO_CHATGPT_CODEX_GITHUB_2026-11-07.md) incorpora o encaminhamento direto de tarefas e divergências ao Codex, com revisão independente e intervenção manual quando necessária.
- A decisão preserva a arquitetura, as permissões e os gates vigentes. As condições experimentais dos testes não se tornam configurações operacionais.

## 2026-10-29 — CP340: validação conectada Django READ ONLY do leitor

- CP340 registra o sucesso [Actions 40877254997](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40877254997), commit `b44278b1`: identidade/sessão Django READ ONLY e cinco ACLs Q0 validadas em conexão real. Preflight Neon e correção mínima de ACL do leitor, `default_transaction_read_only=on` persistido. Secret READ ONLY `OES_PG_A4_READER_PASSWORD` mantido por decisão do usuário, sob governança proporcional; sem valores registrados. Executor Q0 HARD HOLD; Marco B OPEN, E9 NO-GO.

## 2026-10-29 — CP339: Q0 Django offline, CI 257/257 PASS

- CP339 consolida readback pós-contexto dormente, tratamento de incerteza transacional e regressão CI [40872403076](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40872403076) SUCCESS (257/257 offline). Sem DML Neon, sem commit ORM conectado, HARD HOLD preservado; Marco B OPEN.

## 2026-10-29 — CP338: Django Q0, CI offline 253 PASS

- CP338: verificação positiva Q0 e metadados preparatórios dormentes; testes Django offline [40862416668](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40862416668) SUCCESS 253/253. Sem execução Neon, persistência conectada ou promoção de gates. Próximo: proposta nominal integrada Django auth → Q0 → commit → readback, com Marco B OPEN e validação científica pendente.

## 2026-10-29 — CP337: reconciliação separada do candidato Django ORM Q0

- CP337 consolida A1–A4. Commits `23afaadb` e `79bd9c68` alteraram exclusivamente receita dormente para reconciliador independente e fechamento em exceção de callback. Sem CI posterior, DML Neon ou habilitação de escritor; HARD HOLD e gates preservados.

## 2026-10-29 — CP336: continuidade PF-I03 Q0

- CP336 criado em `archive/handoffs/oes/OES_Continuidade_2026-10-29_CP336.md`, com ponteiros README e STATE atualizados. Sessão Django científica READ ONLY PASS (Actions 40816706429); reconciliação Q0 offline após falha PASS (Actions 40819580824). Escritor conectado HARD HOLD, sem DML Neon e sem promoção de gates.

## 2026-10-28 — CP331, continuidade auth sintética

- G2-P1 conectado READ ONLY PASS, G2-P2-A inventário PASS, G2-P2-B offline 197 PASS; preflight catalogal administrativo identificou acessos INSERT/DELETE e USAGE nas sequências para eventual provisionamento. Sem DML no Neon. CP331 atualizado como ponteiro de continuidade; execução operacional segue bloqueada.

## 2026-10-28 — B2-M1 migrations Django PostgreSQL PASS

- Execução manual autorizada [40730386136](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40730386136), SHA `5bd718263d4462a3b2fe4bef6b9cb8e91d869f22`, **SUCCESS**, 16/16 migrations, 49 objetos no schema `django_auth`.
- Postflight confirmou histórico completo e ContentTypes/Permissions em schema de autenticação; estruturas científicas inventariadas permaneceram iguais (315 registros, mesmo SHA-256). Workflow desabilitado novamente em `31fd4dbb`; segredo B2-M1 aguarda exclusão confirmada. Sem liberação de operação, dados reais ou escrita HTTP.

## 2026-10-28 — CP330 e prontidão documental B2-M1

- Banco `oes_sandbox` com schema `django_auth`; Gate A PASS e B1 migrador efêmero PASS. B2-P0 constatou search_path padrão `public` na sessão Neon; B2-P1 Django conectado [40727429944](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40727429944) **SUCCESS**, `PASS_READ_ONLY_DJANGO_AUTH_SCHEMA`.
- Workflow B2-P1 novamente desabilitado; segredo excluído conforme declaração do responsável.
- B2-M1 workflow manual de migrations preparado e **desabilitado**; preflight, allowlist, fingerprints e postflight implementados; CI offline [40729253488](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40729253488) **191/191 PASS**. Nenhuma migration PostgreSQL executada.
- CP330 publicado como snapshot operacional. Documento 362, Marco B OPEN, G2-P2B operacional NO-GO, E9 NO-GO e Fase 5 NOT_STARTED preservados. B2-M1 exige autorização específica.


## 2026-10-28 — Django autenticado SQLite + Neon sintético READ ONLY integrado PASS

- Preparados ambiente de autenticação SQLite efêmero, verificação Q0 GET-only, leitor científico opcional e executor conectado `scripts/check_auth_pg_integrated_readonly.py`; CI offline [40699959556](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40699959556) **166/166 PASS** (155 principal + 11 autenticação).
- Ensaio conectado **uma única vez**, aprovado especificamente, workflow `oes-auth-pg-integrated-readonly-manual.yml`, [run 40701127859](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40701127859), `main` SHA `b5d74b3da90c3be4ebe80fbd233683713c4a0acc`, tentativa 1, **SUCCESS**; log `PASS SQLITE_AUTH_PG_READ_ONLY_SYNTHETIC_THREE_LINKS_Q0_WRITE_BLOCKED`. Comprovada coexistência de sessão/autorização sintética em SQLite e leitura Neon como `oes_pg_a4_reader`, com três vínculos e HTML; migrations limitadas ao SQLite.
- Responsável **declarou exclusão** do segredo temporário `OES_PG_A4_PASSWORD`; não verificada independentemente. Não repetir o workflow, nem promover operação. G2-P2B operacional NO-GO, E9 NO-GO, Marco B OPEN, Fase 5 NOT_STARTED. Próxima atividade: avaliar lacunas de preparação Q0 persistente autenticada sem novas execuções conectadas.

## 2026-10-28 — Q0 Django–PostgreSQL sintético com commit e replay PASS (sem novo checkpoint)

- Consulta catalogal READ ONLY validou `oes_qprep_login` com herança de `oes_qprep_writer` e SELECT/INSERT nas cinco tabelas Q0, sem ajustes de roles/grants.
- Tests offline Q0 de replay, conflito e escopo atual incluídos na CI: run 40693124102 **143/143 PASS**. Executor sintético persistente e verificações fail-closed adicionados; run 40693704967 **146/146 PASS**.
- Sob aprovação nominal `Q0_SYNTHETIC_COMMIT_ONCE`, execução manual única [40695250735](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40695250735), branch main, **SUCCESS**, log `PASS Q0_SYNTHETIC_COMMIT_REPLAY_CONFLICT_READBACK`. Cinco registros sintéticos persistentes e leitura posterior, idempotência e conflito verificados pelo executor; Q1, rota HTTP de escrita e produção permanecem indisponíveis.
- Responsável **declarou exclusão** do segredo `OES_QPREP_LOGIN_PASSWORD`; sem verificação independente por API. CP329 mantido; G2-P2B operacional NO-GO, E9 NO-GO, Fase 5 NOT_STARTED. Não repetir ensaio nem ampliar escrita sem decisão própria.

## 2026-10-28 — Marco técnico Django–PostgreSQL integrado READ ONLY (sem novo checkpoint)

- Publicada a rota GET-only `/synthetic-pg-links/`, leitor PG-A4 existente reutilizado, template HTML e seis testes offline. Run [40689017577](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40689017577) **SUCCESS: 136/136 PASS**.
- Verificação conectada estritamente sintética via workflow manual existente `oes-pg-a4-connected-smoke.yml`, run [40691185683](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40691185683) **SUCCESS**, confirma três vínculos Study–Report, proveniência e HTML Django; SHA `59754c1a61d864399b60093ff29b5642b7c3993e`.
- Responsável confirmou exclusão do segredo temporário `OES_PG_A4_PASSWORD` após o ensaio (sem confirmação independente por API). Nenhuma alteração de roles/grants, credenciais PostgreSQL, DML/DDL, migrations ou deploy; nenhum gate científico/operacional promovido. Continuidade Django-first em Q0/Q1; CP329 e Documento 362 preservados.

## 2026-10-28 — CP329 / Documento 362: simplificação proporcional de governança técnica

- Responsável aprovou expressamente `SIMPLIFICACAO_PROPORCIONAL_GOVERNANCA_TECNICA`: suspender/deferir PF-I04/P4 como experimento autônomo, preservar evidências A37–A42, substituir microgates por regimes futuros de autorização conforme risco, simplificar credenciais sintéticas e priorizar integração Django–PostgreSQL.
- Documento 362 e checkpoint CP329; A41 continua PASS **apenas** no PostgreSQL 18 descartável. A42 teve v1/v2/v3 e parecer locais, sem execução e com SHA-256 registrados no checkpoint; fontes integrais publicadas em `archive/handoffs/oes/artifacts/P4-A42/`.
- Nenhum SQL Neon, alteração de roles/grants/credenciais, segredo, workflow conectado, deploy, coleta factual ou serviço pago autorizado ou executado pela presente decisão. Gates gerais mantidos. Próximo passo: análise offline de suficiência funcional e teste mínimo Django–PostgreSQL.

## 2026-10-28 — CP328 / P4-A41: PASS integral em PostgreSQL 18 isolado, nenhuma conexão Neon

- Publicados candidatos v3 de setup, postflight (28 checks) e cleanup para reconhecer autogrants PostgreSQL 18 do criador. Originais A37/A39 mantidos; SHA256 e Git blob conferidos.
- Fixture `scripts/oes_p4_a41_pg18_disposable.py` e workflow A41 com postgres:18 em contêiner GitHub Actions. Run 40631051160 falhou somente em asserção pós-cleanup da própria fixture; corrigida. Run **40631160589 SUCCESS** provou setup, rollback-only GRANT/SET LOCAL ROLE/REVOKE, postflight de 28 checks, rejeição de terceiro, lockdown NOLOGIN PASSWORD NULL, cleanup e verificação final. Nenhuma operação Neon.
- A41 workflow retornou a `workflow_dispatch` (sem push), A40 já manual, A32/A35 conectados permanecem if:false. Evidência `archive/handoffs/oes/artifacts/P4-A41/OES_PF-I04_P4-A41_PG18_V3_VALIDATION_PASS_WITH_LIMITS.md`.
- Publicado **CP328** e atualizado ponteiro canônico. Próxima P4-A42: desenhar/aprovar preflight catalogal **READ ONLY** do login trial em ambos sentidos antes de qualquer setup Neon. Gates operacionais não alterados.

## 2026-10-28 — P4-A40: execucao real em PostgreSQL 18.6 descartavel identifica NO-GO do setup

- Novo harness Python e workflow isolado em GitHub Actions testaram fixture PG18 sem Neon, segredos reais ou dados Django/Q0. Três runs: 40630179968 (guarda endereco Docker), 40630287399 (contagem substituicao OID), 40630416910 (falha real `HOLD A39 setup: target not pristine` apos CREATE ROLE dentro de transacao abortada).
- Confirmado pela documentação PostgreSQL 18 que CREATEROLE não-superusuário recebe autogrant ADMIN TRUE/INHERIT FALSE/SET FALSE na role criada; asserção zero associações target no setup A39 v2 torna-o inexequível nessa fixture. SQLs canônicos imutáveis. Trial, postflight, lockdown e cleanup **NÃO VALIDADOS**.
- Workflow A40 voltou a `workflow_dispatch` sem trigger de push. Parecer e evidências em `archive/handoffs/oes/artifacts/P4-A40/OES_PF-I04_P4-A40_PG18_DISPOSABLE_RESULTADO_NO_GO.md`. CP327 segue vigente; próximo P4-A41 revisão v3 OFFLINE, sem novos grants/Neon.

## 2026-10-28 — P4-A39: correcoes offline e separacao de revogacao de credencial

- Publicados candidatos v2 sob HOLD: postflight de 26 checks (membership, dependencias e sessoes), setup reforcado, lockdown `NOLOGIN PASSWORD NULL` com COMMIT proprio e cleanup restrito posterior em transacao independente. `pg_shdepend` exclui somente arestas de `pg_auth_members` esperadas no PostgreSQL 18, auditadas explicitamente pelo catalogo de memberships.
- Confirmados SHA-256 e Git blob dos quatro arquivos; parecer em `archive/handoffs/oes/artifacts/P4-A39/OES_PF-I04_P4-A39_REVISAO_V2_GATES_E_HASHES_HOLD.md`. Apenas analise lexica/estatica; sem validacao PG18, SQL Neon, alteracao de senha, workflow ou segredo. Originais A37 preservados.
- Proxima P4-A40: teste descartavel PostgreSQL 18 fora do Neon antes de qualquer gate real. CP327 ainda vigente e todos os controles operacionais HOLD.

## 2026-10-28 — CP327 / P4-A35–A38: SQLs de ensaio sintético preservados, HOLD operacional

- O responsável criou `oes_p4_trial_login` com senha temporária e relatou verificação catalogal de zero memberships e associação original `oes_django_migrator`→`oes_sandbox_owner` OID 155649 intacta. Não cadastrada credencial GitHub e não executado SQL pelo assistente.
- P4-A37 recusou conceder membership de migrador/owner ao login temporário e propôs alvo vazio `oes_p4_trial_target`, NOLOGIN, para testar grantor, SET LOCAL ROLE, REVOKE e ROLLBACK sem direitos Django/Q0.
- P4-A38 persistiu byte-identicamente quatro SQLs de setup (COMMIT), trial (ROLLBACK), postflight (SELECT) e cleanup (COMMIT) em `archive/handoffs/oes/artifacts/P4-A38/`, com SHA256/Git blob conferidos. Auditoria estática: 9/19/1/8 instruções superiores; **nenhum SQL executado no PostgreSQL**.
- Auditoria independente identificou bloqueios: postflight não inventaria todas as associações e dependências do target, nem certifica sessão/branch; cleanup não possui prova independente de senha nula; workflow A35 usa owner/A29 e permanece `if:false`. **Requer SQL v2 revisado antes de qualquer gate**; preservar originais históricos.
- CP327: `archive/handoffs/oes/OES_Continuidade_2026-10-28_CP327.md`. Gates Marco B OPEN, G2-P2B NO-GO, E9 NO-GO, readiness NOT_READY e Fase 5 NOT_STARTED inalterados. P4-A39 somente correção documental.

## 2026-10-26 — CP305 / encerramento técnico restrito W2a

- Documento 335 registra criação aprovada de `oes_qprep_writer NOLOGIN` e grants mínimos no Neon sintético, com verificações positivas e negativas por catálogo READ ONLY. Associação administrativa do owner ao novo papel, ADMIN TRUE / INHERIT FALSE / SET FALSE, compatível com mecanismo PostgreSQL CREATEROLE; nenhuma revogação ou cleanup. W2a fechado apenas no escopo role/ACL; W2b/W3, SET ROLE, DML, Django e E9 permanecem bloqueados. CP305 vigente.

## 2026-10-26 — CP303 / encerramento e handoff PF-I02

- Doc.334 reconciliado no Freshness Gate; revisão crítica pendente para gate NOLOGIN sintético, sem aprovar SQL/GRANT, conexão Django ou E9. CP303 vigente.

## 2026-10-26 — CP302 / ledger criado na branch sintética

- Criada e verificada investigation.question_command_receipt segundo Doc330 e autorização expressa; writer ainda inexistente. CP302 vigente, sem habilitação HTTP.

## 2026-10-26 — CP301 / Doc.329: replay offline e justificativa Q1

- CI 40266729081 success após correção de indentação; persistência e writer PostgreSQL não implementados. Checkpoint CP301 vigente.

## 2026-10-26 — CP300 / Documento 319: teste Q0→Q1 sintético e limpeza

- T1 Q0 e T2 Q1 verificadas no banco sintético, integridade da pergunta original e um único current; limpeza exata e zero resíduos. Sem role/grants, Django ou E9. CP300 vigente.

## 2026-10-26 — CP299 / Documento 317: migração sintética Q0-only validada

- DDL estrito Doc. 316 aplicado uma vez no banco oes_sandbox, branch sintética, sem DML, usuários/grants ou deploy. Verificações de catálogo confirmaram as pós-condições. CP299 vigente.

## 2026-10-25 — CP298 / Documento 311: pacote único PF-I02-I01

- Consolidação dos Docs. 306–310: sequência I01-A Django auth offline, I01-B desenho/adequação do esquema, I01-C gate PostgreSQL conectado autorizado, I01-D integração transacional Q0→Q1. Nenhuma execução aprovada; gates E9 e A3 preservados. CP298 vigente.

## 2026-10-25 — CP297 / Documento 305: PF-I01 encerrado tecnicamente em escopo offline

- Correções PF-I01-R1 e CI 40243932508 completed/success. Parecer de aceite técnico restrito AC01–AC10 com reservas: sem auditoria humana, sem integração PostgreSQL dinâmica, sem publicação. Marco B ainda aberto; E9 NO-GO. CP297 publicado.

## 2026-10-25 — CP296 / Documento 304: PF-I01 Django N2 offline

- Snapshot JSON N2 original preservado via CI 40242962374; nova rota GET-only Django com hash pinado, HOLD para arquivo inválido e testes negativos. Workflow 40243303174 completed/success. Aceite restrito, sem prontidão operacional, E9/A3 ou integração SQL. Doc. 304 e CP296 publicados.

## 2026-10-25 — CP295 / Documento 300: prioridade de piloto técnico-funcional integrado

- M2-A7: aprovada mudança de direção para integrar capacidades existentes com requisitos de usuário; encerrada ampliação rotineira de demonstrações isoladas. Escopo mínimo e critérios PF-01–PF-10 propostos, sujeitos a contrato e gates futuros. Nenhuma implementação, definição retroativa de Marco B, SQL conectado ou implantação autorizada.

## 2026-10-25 — CP294 / Documento 299: integração Q–I–P histórica restrita

- M2-A1–A6 consolidadas, CI offline 40237401239 completed/success para testes negativos de IDs/vínculos e determinismo. Não representa fluxo operacional, revisão científica ou encerramento do Marco B; E9 NO-GO.

## 2026-10-25 — CP293 / Documento 298: fechamento documental F2 e E9 bloqueada

- Q0–Q2 e roteamento suficientes apenas para preparação documental interna. E9 permanece NO-GO. Documento 298 publicado; CP293 consolidado para continuidade. Nenhuma autorização operacional ou científica ampliada.

## 2026-10-25 — CP292 / Documento 297: suficiência documental interna da Alternativa A

- M1-A9 desenhou T01–T08; M1-A10 registrou linha de base histórica com 6 PASS estruturais e 2 PARTIAL; M1-A11 reproduziu integralmente N2 dCBT-I com CI específica run **40226403431 success**, após correção do import Python no primeiro run 40226336905.
- Alternativa A **encerrada no escopo documental interno restrito**, sem prontidão externa/operacional, avaliação humana ou A3. Próximo exame documental F2, sem autorização de implementação.

## 2026-10-25 — CP291 / Documento 296: Alternativa A e E01–E04 técnico-editorial restritas

- Alternativa A (consulta documental controlada da Ficha N2) aprovada. M1-A6–M1-A8 identificaram e especificaram melhorias E01–E04, autorizadas e implementadas em commits be0e71f, 26946d8, aec3898, 50926dc e f82ee42, com workflow N2 offline separado.
- CI específica run **40225338793 success**; CI geral run **40221429351 failure** por preflight histórico B1R1 após início do cronograma, embora F3-TEMPLATE e RC01 tenham passado. E01–E04 encerradas apenas no escopo técnico-editorial específico; sem publicação externa, qualificação científica independente ou promoção de readiness.

## 2026-10-25 — CP290 / Documento 295: reavaliação e reutilização funcional N2

- M1-A1–M1-A4 analisaram macroatividades, nove produtos, papéis de usuários e percurso funcional F1 centrado na Ficha N2, priorizando reutilização e evitando interface Django duplicada. Artefatos N2 e caso dCBT-I A2 já existem; template atual v0.2, PASS v0.1 histórico não extrapolado.
- Documento 295 consolida diagnóstico (não autorização de F1), CP290 fixa próximo passo: comparação de alternativas de primeiro uso funcional. Nenhuma nova CI, código, acesso conectado ou requisito de stack liberado. Marco B piloto amplo aberto; Fase 4 documental, readiness NOT_READY, Fase 5 NOT_STARTED.

## 2026-10-25 — CP289 / Documento 294: P3 suficiência técnico-demonstrativa restrita aprovada

- P3-A1 diagnóstico, P3-A2 matriz de rastreabilidade e P3-A3 parecer favorável; responsável aprovou expressamente o parecer. P3-A4 formaliza Documento 294: Marco A encerramento técnico **restrito** do demonstrador P1/P2; Marco B piloto amplo ainda aberto. Sem novas CI, código ou serviços.
- Docs. 287–293 e gates preservados; avaliação científica independente diferida, conexão/produção não homologadas; Fase 4 documental apenas, readiness NOT_READY, Fase 5 NOT_STARTED. Próxima avaliação de macroatividades técnicas, operacionais e científicas remanescentes.

## 2026-10-25 — CP288 / Documento 293: encerramento técnico restrito de P2

- P2-A5 entregou interface Django GET-only `/synthetic-path/` ilustrativa, fail-closed, sem execução dinâmica P1/Neon/SQL; P2-A6 adicionou cobertura Chromium para quatro páginas em três viewports, commit `3901787f9c6a8d177f236f30310624d4a993a402`.
- CI `40217150462` (Django) e `40217256102` (Chromium) `completed/success` no mesmo SHA; artefato Chromium registrado, sem inspeção individual de screenshots e sem auditoria de totais dos logs. Doc. 293: `P2_CLOSED_TECHNICAL_RESTRICTED_SYNTHETIC_PRESENTATION`.
- P3-A1 é a próxima análise de suficiência funcional; piloto aberto, sem pesquisadores, nenhuma prontidão operacional/científica declarada ou gate conectado alterado.

## 2026-10-25 — CP287 / Documento 292: P2 alternativa B aprovada e contrato formalizado

- P2-A1 avaliação proporcional: falta visualização conjunta, não demonstração dinâmica HTTP. P2-A2: responsável aprovou alternativa B em modo médio. P2-A3: Documento 292 formaliza página Django sintética segregada somente leitura, nove campos P1-A3 e critérios P2-AC01–P2-AC08; próxima P2-A4 especificação de implementação, ainda sem autorização de código.
- Nenhum teste novo, nenhuma implementação ou alteração operacional. Docs. 287–291, gates de segurança/factual, Fase 4 documental apenas, readiness NOT_READY e Fase 5 NOT_STARTED permanecem.

## 2026-10-25 — CP286: checkpoint de continuidade para P2

- CP286 publicado após o Documento 291: P1-A3 validado offline 107/107 PASS, oito testes novos PASS (Actions 40214460778); Django documental já encerrado restritamente (50/50 Django, 9/9 Chromium). Sem homologação científica ou PostgreSQL conectado.
- Preservados documentos 287–290: diferimento da dupla autenticação no piloto, evitar workarounds, avanço técnico sem pesquisadores e reavaliação futura de requisitos. Próximo P2-A1 contrato proporcional de apresentação sintética segregada, sem implementação automática. Nenhum gate factual liberado.

## 2026-10-25 — Documento 291: encerramento restrito P1-A3

- Primeira CI 40198850247 falhou em 3 testes; correção `event_log` no commit `3c9672e0`; CI 40214460778 **107/107 PASS**, incluindo 8/8 testes novos.
- P1-A3 encerrado somente offline; próximo P2 contrato de apresentação sintética. Nenhuma ampliação dos gates factual, científico ou operacional.

## 2026-10-25 — Documento 290: piloto funcional sem pesquisadores

- Registrada indisponibilidade atual de pesquisadores no projeto como restrição à avaliação científica externa, sem bloquear trabalho técnico sintético.
- Prioridade P1 integração sintética controlada, depois P2 apresentação e P3 verificação funcional; primeira atividade é mapear interfaces existentes, sem implantação ou SQL conectado. Requisitos de stack e avaliação especializada seguem diferidos, não dispensados. Captura factual permanece bloqueada.

## 2026-10-25 — Documento 289: encerramento técnico restrito Django

- Validações após refinamento editorial no HEAD `2c7df6d0538cf0be06a44e10b49e4d9dc3a72af5`: Actions 40196984551 Django **50/50 PASS** e 40197070277 Chromium **9/9 PASS**.
- Declarado encerramento **exclusivo** da entrega editorial/documental, sem homologação científica, sem PostgreSQL conectado, sem encerramento do piloto e sem autorizar captura factual. Próxima prioridade: roteiro demonstrativo para avaliação por pesquisadores.

## 2026-10-25 — CP285: reavaliação do piloto e auditoria Django

- Reavaliadas macroatividades conforme Documento 288: priorizar percurso científico-documental com evidência, estudo, relatórios, fontes e limites; diferir infraestrutura e autenticação definitivas se não indispensáveis, sem interpretar diferimento como controle atendido.
- Auditoria por inspeção das rotas, domínio, fixtures, templates, CSS e validador Chromium. NCT01438697 documentado com dois relatórios de um estudo; NCT07836491 permanece não reconciliado. Não houve novo julgamento científico.
- Refinamento editorial aprovado e publicado `359a8d3cd5f8883db4fd8d4f8cba766f462ea81f` nos três arquivos de apresentação apenas; validações Django e navegador para esse commit **pendentes**.
- Preflight administrativo Neon somente leitura confirmou lacuna de ACL para identidade única com privilégio mínimo; nenhuma alteração em banco/roles/grants/credenciais. Ensaio PostgreSQL conectado não autorizado. Captura factual bloqueada.

## 2026-10-25 — CP284: checkpoint preventivo de continuidade

- D2-I-C: teste com funções E6 reais, conexão simulada única, commit `ab37802c0811cc393797fc7db36347e60469d780`; Actions [40194548767](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40194548767), **99/99 PASS**, quatro novos testes PASS. Apenas offline.
- Decisões canônicas Documentos 287 e 288: autenticação de dois logins independentes diferida do piloto, requisitos diferidos revisitados na definição da stack, foco no objetivo principal; não antecipar infraestrutura transitória.
- CP preventivo; nenhuma autorização operacional adicional, sem conexão/escrita/limpeza Neon, sem GET factual.

## 2026-10-25 — Documento 288: foco no piloto e revalidação posterior de requisitos

- Formalizada orientação do responsável: não implementar workarounds de stack provisória; documentar requisitos relevantes diferidos e reavaliá-los obrigatoriamente quando a stack completa for definida ou estiver em definição. Manter gates essenciais e bloqueios factuais.

## 2026-10-25 — Documento 287: decisão de escopo D2-I-C

- Decisão do responsável: retirar do piloto inicial a exigência de autenticação com dois logins independentes, prevista no Documento 285. Preservar privacidade, integridade, proveniência, TLS, menor privilégio, cleanup e gates factuais. Modelo de identidade única exige novo contrato e validação; nenhuma alteração de infraestrutura/código autorizada.

## 2026-10-25 — CP283: D2-I-B composição offline validada

- Django integrado ao adaptador E6 real com conexões simuladas: commit `5511eff6598b11b18b6cb47966a1c2b52fb70830`; CI [40192039182](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40192039182), Django check PASS, 50/50 PASS, quatro novos testes PASS.
- D2-I-B `CLOSED_TECHNICAL_RESTRICTED_OFFLINE`. Autenticação conectada, TLS, cleanup e prontidão operacional não demonstrados. Gate D2-I-C pendente.

## 2026-10-25 — CP282: validações Django offline D2-I-A e D2-I-B

- D2-I-A: GitHub Actions [40190923646](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40190923646), commit `6352fcc1fb19cd03cafcbd93230189b56058115e`, Django check PASS, **39/39 PASS**, seis testes novos.
- D2-I-B: GitHub Actions [40191544839](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40191544839), commit `60e088af4a1bc1fb05ba889f2893598fc0608f47`, Django check PASS, **46/46 PASS**, sete testes novos.
- Ambos exclusivamente offline: orquestrador de D2-I-B injetado/simulado, composição dos adaptadores reais pendente. Nenhuma conexão PostgreSQL, captura factual ou promoção operacional.

## 2026-10-25 — CP281: decisão aprovada de deferimento G2-I2 ao piloto integrado

- Proprietário aprovou o Documento 285: não repetir G2-I2 isolado; preservar prova de autenticação independente, privilégios mínimos, integridade e cleanup como gate obrigatório do piloto integrado.
- Macroprioridades D2: mapear lacunas do piloto, integração mínima, validação sintética conectada autorizada separadamente e eventual gate factual posterior. Sem G2-I2, DML, mudanças em roles ou workflows nesta decisão; Fase 4 apenas documentalmente encerrada, D2 parcial e Fase 5 não iniciada.

## 2026-10-24 — CP280: G2-I1 encerrado inconclusivo; logins descartáveis removidos

- Logins temporários criados e ACL mínima confirmada; workflow conectado G2-I1, somente metadados, execução [40140467057](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40140467057) falhou. Segunda tentativa autorizada, não executada por bloqueio de ferramenta.
- Diagnóstico sanitizado e 8 testes de simulação adicionados, sem evidência de regressão remota completa.
- Limpeza no Neon: NOLOGIN, nenhuma sessão, REVOKE seletivo pelo grantor e DROP de ambos; 0 logins temporários e 0 linhas privadas; proveniência total 1; papéis permanentes NOLOGIN e NOINHERIT.
- Status: `G2_I1_CLEANUP_PASS / AUTHENTICATION_INCONCLUSIVE / G2_I2_NOT_AUTHORIZED / FACTUAL_BLOCKED`. Próximo passo: reavaliação proporcional, sem repetição implícita. Ver CP280.

## 2026-10-24 — CP279: preparação G2 documentada e CI offline 87/87 PASS

- G2-P1: consultas Neon exclusivamente leitura e metadados na branch `br-gentle-hall-b6jaxehf`, DB `oes_sandbox`: tabela privada 0 linhas; proveniência PG-A4 UUID `a4300000-0000-4000-8000-000000000001` 1 linha; ACL mínima atestada; 16 colunas confirmadas, sem acesso ao `raw_payload`.
- G2-P2: definido plano mínimo de driver Python, sessões independentes com privilégio mínimo, TLS, integridade SHA-256, tratamento de falha pós-commit e limpeza exata; somente desenho.
- G2-P3: controle offline de identidade `e6_g2_identity_gate_offline.py` mais oito testes no commit `d9780153a7d73e96bca3533362f5a088210d9dd8`. CI [40135713382](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40135713382), job `120996673027`, **87/87 PASS**.
- Avaliação: preparação documental/offline suficiente para discutir gates operacionais, mas **G2 não está operacionalmente pronto/aprovado**; exige decidir rota de duas autenticações, compatibilidade de driver e defaults, cleanup e autorizações independentes G2-I1 e G2-I2. E6-G1 factual bloqueado. Nenhuma mutação ligada ao CP279.

## 2026-10-24 — CP278: encerramento técnico restrito G1, 79/79 PASS offline

- G1-A5: adaptador de metadados de proveniência offline e cinco testes no commit `56b38a783e4f3df234ee778fff3638d9180bcd96`; contrato de timestamps ISO para `datetime` UTC-aware e `source_name` fixo, sem mexer no capturador factual.
- G1-A6: CI [40133870873](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40133870873) comprovou **73/73 PASS** no commit G1-A5.
- G1-A7: adaptador de roundtrip com leitor privado DB-API injetado + seis testes de mocks no commit `ef26b03cbbf9f038c31eb2ee146d45f10b0453ca`, sem rede/driver/Neon.
- G1-A8: CI [40135045815](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40135045815), job `120994679254`, commit `ef26b03cbbf9f038c31eb2ee146d45f10b0453ca`: **79/79 testes PASS, nenhum erro/falha**, incluindo seis testes novos.
- Aceite: G1 `CLOSED_TECHNICAL_RESTRICTED_SYNTHETIC_OFFLINE_ONLY`. G2 conectado **não autorizado**, sem prova de autenticação independente ou comunicação real com PostgreSQL; E6-G1 factual segue bloqueado e nenhum raw JSON é publicável.

## 2026-10-24 — CP277: G1 leitor privado offline e regressão 68/68 PASS

- G1-A1 autorizado pelo proprietário para implementação apenas offline (sintético, mocks e conexão injetável; sem Neon, rede, credenciais ou liberação factual).
- G1-A2 implementou o leitor privado parametrizado `e6_private_reader_offline.py` e cinco testes no commit `78a2d3a9bef2c203c9a9b2f3e6068610e061dcd8`; sem conexão/driver PostgreSQL ou alterações de ACL/workflow.
- G1-A3 verificou estrutura da tupla (id, sha256, bytes, payload) e relatou 5/5 testes locais, mantendo a suíte integral pendente até a execução remota.
- G1-A4: execução oficial GitHub Actions [40133419311](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40133419311), job `120989797624`, commit `78a2d3a9bef2c203c9a9b2f3e6068610e061dcd8`, `python -m unittest discover -s tests -v`: **68 testes PASS, 0 falhas, 0 erros**. Cinco novos casos listados individualmente nos logs. Não demonstra conexão, autenticação independente ou GET factual.
- CP277 vigente; próxima atividade: compatibilidade da proveniência e integração offline do leitor com o orquestrador, sob a autorização G1 já aprovada e um `Prossiga` por atividade; G2 permanece sem autorização.

## 2026-10-24 — CP276: proveniência PG-A4 reconciliada, B2 delimitado, integração proposta

- A1: fonte exata do registro de proveniência identificada em `database/fixtures/pg_a4_g2b_synthetic.sql` (`provenance.record`, UUID `a4300000-0000-4000-8000-000000000001`) e consulta `applications/oes_web/evidence/synthetic_pg_reader.py`. A assertiva conectada histórica do run `40110909348` testava essa tabela; `evidence.result_source=0` não demonstra perda. Persistência atual do registro não reatestada.
- A2: recomendação documental de encerramento técnico restrito do ensaio B2, sem ampliar o aceite do Documento 284: INSERT sintético, leitura SHA-256, limpeza e reversão PASS; duas autenticações de login e integração Python conectada não comprovadas.
- A3: proposta documental de gate G1 de implementação/testes offline sem rede e G2 de validação Python/PostgreSQL conectada **somente sob aprovação separada**. Pendências concretas: adaptação explícita de `source_name`/timestamps e tratamento de HOLD quando readback falha após commit. Sem código, SQL, testes novos, GET factual, secrets ou modificações no workflow.
- CP276 vigente. E6-G1 factual permanece bloqueado, `if: ${{ false }}`, JSON bruto fora de artifacts públicos, prontidão `NOT_READY`, D2 `PARTIAL`, Fase 5 `NOT_STARTED`.


## 2026-10-24 — D2-E6: piloto PostgreSQL privado, execução sintética B2 e CP275

- Política de retenção: dados JSON brutos originais não podem estar disponíveis para download público no GitHub, incluindo artifacts e logs; armazenamento privado PostgreSQL apenas no piloto (Docs 269–270).
- Encerrados restritamente adaptador e integração offline; CI [40125394727](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40125394727) com **57/57 PASS** e CI [40126123398](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40126123398) com **63/63 PASS** (Docs 278–280).
- Pré-voo de ACL B1 atestado pelo proprietário no Neon SQL Editor (Doc 282). Opção 1 escolhida: `SET ROLE` controlado, sem dois logins independentes (Doc 283).
- B2, autorizado expressamente, concluiu um INSERT de **18 bytes estritamente sintéticos** como writer, readback como verifier com SHA-256/contagem idênticos, DELETE do ID e revogação seletiva de duas concessões temporárias (Doc 284). Tabela privada com **0 registros**, grants históricos do `cloud_admin` preservados e login descartável `NOLOGIN`; nenhuma credencial nova, GET factual ou exposição de payload bruto.
- Fixture PG-A4: 2 estudos, 2 relatórios, 3 vínculos conferidos; **uma proveniência da projeção Django** consta na run histórica 40110909348, mas sua tabela/consulta exata não foi reconciliada com a leitura atual de `evidence.result_source=0`. Pendência explícita, sem inferir perda.
- **CP275** ativado; Fase 4 `CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY`, D2 `PARTIAL`, Fase 5 `NOT_STARTED`. Workflow factual continua `if: ${{ false }}` com artifact antigo não utilizável; E6-G1 **não autorizado**. Próxima atividade: localizar fonte da proveniência PG-A4 e concluir seu invariante, sem repetir B2.

# Changelog

Este arquivo registra mudanças metodológicas consolidadas no Observatório de Evidências em Saúde — OES.

Durante a fase de concepção, os documentos são vivos e o histórico Git preserva alterações intermediárias. Entradas neste changelog correspondem a marcos ou decisões consolidadas relevantes.

## 2026-10-03 — Inicialização do repositório

### Adicionado

- Repositório definido como fonte canônica do projeto.
- README com visão geral, fluxo metodológico e arquitetura documental prevista.
- Documento 00 — Concepção.
- Documento 01 — Escopo Científico e Taxonomia das Perguntas.
- Documento 02 — Arquitetura de Níveis de Investigação e Produtos.
- Documento 03 — Entrada, Triagem e Roteamento Metodológico.
- Documento 10 — Busca e Recuperação de Evidências.

### Decisões estruturais registradas

- Metodologia antes da automação.
- Pergunta científica precede busca definitiva.
- Ausência de pirâmide universal de evidência.
- Risco de viés e certeza do corpo de evidências são processos distintos.
- Profundidade N0–N4 e manutenção M0–M3 são dimensões independentes.
- Ficha de Evidência é candidata à unidade persistente central.
- Roteamento inicial baseado em regras e justificativa, sem score numérico.
- Estudo e publicação serão entidades distintas.
- Busca científica deverá ser auditável e proporcional ao nível de investigação.
- IA será ferramenta de apoio, não fonte de evidência.


## 2026-10-03 — Mecanismo formal de continuidade

### Adicionado

- Template canônico de abertura e continuidade.
- Arquitetura `snapshot + pointer` para checkpoints.
- Ponteiro operacional único em `archive/handoffs/oes/README.md`.
- Checkpoint inaugural `CP01`.
- Freshness Gate obrigatório antes de retomadas.
- Diagnóstico de Continuidade obrigatório.
- Separação entre `STATE.md` (painel vivo) e checkpoints (snapshots imutáveis).

### Regra operacional

`Template canônico → README/pointer → checkpoint vigente → Freshness Gate → Diagnóstico de Continuidade → retomada controlada`

Checkpoints são artefatos operacionais e não normativos. A documentação canônica vigente prevalece em caso de conflito.


## 2026-10-03 — Documento 11: Elegibilidade, Triagem e Seleção

### Adicionado

- `docs/methodology/11-elegibilidade-triagem-selecao.md`.
- `templates/screening-record.md`.

### Decisões metodológicas

- critérios de elegibilidade pré-especificados para investigações formais;
- separação entre registro, relatório/publicação e estudo;
- triagem inicial orientada à sensibilidade;
- dúvida em título/resumo favorece avanço para texto completo;
- relatório não recuperado não equivale a estudo excluído;
- ausência de dado utilizável não implica inelegibilidade;
- motivos de exclusão de texto completo devem ser explícitos;
- múltiplos relatórios devem ser vinculados a um Study ID;
- N4 exige dois revisores independentes para decisão final por texto completo;
- N3 pode utilizar triagem abreviada calibrada e declarada;
- IA pode priorizar e assistir, mas não recebe autorização geral para exclusão silenciosa em N2–N4;
- PRISMA é referência para rastreabilidade do fluxo de seleção.

### Próxima etapa

- Documento 12 — Avaliação de Risco de Viés e Qualidade Metodológica.


## 2026-10-03 — Documento 12: Risco de Viés e Qualidade Metodológica

### Adicionado

- `docs/methodology/12-avaliacao-risco-vies.md`.
- `templates/risk-of-bias-record.md`.

### Decisões metodológicas

- risco de viés, qualidade metodológica, qualidade de relato, aplicabilidade e certeza são constructos distintos;
- não será criado score universal de qualidade;
- instrumentos manterão suas categorias e lógica originais;
- versão exata de cada ferramenta deverá ser registrada;
- RoB 2 será padrão para ensaios randomizados;
- ROBINS-I será candidato padrão para intervenções não randomizadas, com versão fixada por protocolo;
- ROBINS-E será candidato para exposições observacionais;
- QUADAS-3 será padrão para acurácia diagnóstica;
- QUIPS será candidato padrão para fatores prognósticos;
- PROBAST+AI será padrão para modelos de predição;
- JBI será referência central para prevalência, qualitativos e outros desenhos quando apropriado;
- ROBIS será padrão para risco de viés de revisões sistemáticas;
- AMSTAR 2 poderá complementar appraisal de revisões, sem score numérico;
- N3: um avaliador + verificação de todos os julgamentos por segundo avaliador;
- N4: pelo menos dois avaliadores independentes;
- IA poderá assistir, mas não produzirá julgamento final autônomo em N2–N4;
- alto risco de viés não implica exclusão automática;
- aplicabilidade ao Brasil permanece separada da validade interna.

### Próxima etapa

- Documento 13 — Extração e Estruturação de Dados.


## 2026-10-03 — Documento 13: Extração e Estruturação de Dados

### Adicionado

- `docs/methodology/13-extracao-dados.md`.
- `templates/data-extraction-record.md`.

### Decisões metodológicas

- Study, Report e Result permanecem entidades distintas;
- valor originalmente relatado e valor derivado serão preservados separadamente;
- proveniência será obrigatória para dados críticos;
- formulário estruturado será padrão em N2–N4;
- N3: um extrator com verificação por segundo revisor dos dados críticos capazes de alterar resultados ou conclusões;
- N4: extração independente em duplicata para dados de desfecho que alimentem sínteses;
- múltiplos Reports serão vinculados e reconciliados, sem duplicação artificial de estudos;
- discrepâncias entre fontes deverão ser registradas e resolvidas por regra explícita;
- estados de dados ausentes serão diferenciados;
- transformações deverão ser reproduzíveis e manter o valor de origem;
- dados obtidos de gráficos serão identificados como derivados;
- IA poderá auxiliar extração e controle de qualidade, mas não substituir silenciosamente a verificação humana de dados críticos em N3–N4;
- correções deverão preservar histórico e rastreabilidade;
- o futuro modelo de dados deverá suportar múltiplos Reports/Results, proveniência por campo, valores derivados e versionamento.

### Próxima etapa

- Documento 14 — Síntese de Evidências.


## 2026-10-03 — Documento 14: Síntese de Evidências

### Adicionado

- `docs/methodology/14-sintese-evidencias.md`.
- `templates/synthesis-record.md`.

### Decisões metodológicas

- síntese não é sinônimo de meta-análise;
- combinabilidade será julgada clínica, metodológica e estatisticamente;
- cada síntese terá unidade analítica explícita e Synthesis ID provisório;
- escolha entre common/fixed-effect e random-effects não será feita por teste Q ou corte de I²;
- random-effects deverá ser interpretado com heterogeneidade e, quando apropriado, intervalo de predição;
- subgrupos serão preferencialmente pré-especificados e comparados por interação;
- meta-regressão será utilizada com parcimônia;
- análises de sensibilidade testarão robustez e não escolherão o resultado mais conveniente;
- risco de viés deverá ser incorporado à interpretação;
- missing evidence será distinguido do risco de viés interno;
- funnel plot não será tratado como diagnóstico automático de publication bias;
- eventos raros, multi-arm e dependência exigirão métodos específicos;
- network meta-analysis exigirá transitivity e coherence;
- SWiM será referência para relato de síntese quantitativa sem meta-análise;
- vote counting por significância estatística será evitado;
- DTA, prognóstico, predição, prevalência/incidência e qualitativos usarão métodos especializados;
- JBI meta-aggregation será abordagem candidata para síntese qualitativa compatível;
- N3–N4 exigirão análise reproduzível e versionada;
- IA poderá auxiliar, mas não decidirá silenciosamente combinabilidade, modelo ou conclusão.

### Próxima etapa

- Documento 15 — Avaliação da Certeza/Confiança no Corpo de Evidências.

## 2026-10-03 — Documento 15: Certeza/Confiança no Corpo de Evidências

### Adicionado

- `docs/methodology/15-certeza-evidencia.md`.
- `templates/certainty-assessment-record.md`.

### Decisões metodológicas

- certeza será avaliada no corpo de evidências e, em regra, por desfecho/comparação/timepoint/estimando;
- GRADE será a referência central para evidência quantitativa quando aplicável;
- versão/fonte operacional do GRADE deverá ser registrada;
- não haverá score numérico universal de certeza;
- risco de viés, inconsistência, indirectness, imprecisão e missing evidence/publication bias serão julgados explicitamente;
- I² e significância estatística não serão regras automáticas de downgrade;
- ausência de evidência não será classificada automaticamente como certeza muito baixa;
- fatores de elevação serão aplicados apenas quando cabíveis e justificados;
- dupla penalização da mesma limitação entre domínios deverá ser evitada;
- aplicabilidade ao Brasil permanecerá separada da indirectness quando a pergunta-alvo não for especificamente brasileira;
- diagnóstico, prognóstico, predição, prevalência/incidência e exposição usarão orientação específica quando necessária;
- NMA poderá usar abordagem GRADE específica ou CINeMA, com avaliação de evidência direta/indireta e incoerência;
- GRADE-CERQual será o framework preferencial para confiança em achados qualitativos;
- GRADE quantitativo e CERQual não serão convertidos automaticamente um no outro;
- Summary of Findings será utilizado quando apropriado;
- N3 exigirá verificação independente dos julgamentos materiais e N4, pelo menos dois avaliadores independentes;
- IA poderá auxiliar, mas não produzirá autonomamente certeza final em N2–N4;
- certeza permanecerá separada de recomendação.

### Próxima etapa

- Consolidar o modelo conceitual de dados e aprofundar a arquitetura tecnológica do OES.

## 2026-10-03 — Documento 20: Modelo Conceitual de Dados

### Adicionado

- `docs/architecture/20-modelo-conceitual-dados.md`.

### Decisões arquiteturais

- o modelo conceitual é independente de tecnologia;
- entidades científicas, registros operacionais, produtos e artefatos derivados são camadas distintas;
- Question e Investigation são entidades distintas;
- Study, Report e Result permanecem entidades distintas;
- Search possui identidade própria e relação N:M com Reports por meio de Search Hit/Retrieval Record;
- Result preserva proveniência e pode ser documentado por múltiplos Reports;
- Synthesis é entidade explícita com relação N:M com Results por Synthesis Contribution;
- Certainty Assessment é entidade explícita e versionável;
- Ficha de Evidência permanece candidata a objeto persistente composto, sem substituir Study/Synthesis;
- proveniência e versionamento são requisitos transversais;
- o modelo físico somente será definido após validação do modelo conceitual e lógico.

### Transição de fase

- a base metodológica inicial dos Documentos 10–15 passa a sustentar a Fase 2 — Modelo de Dados da Evidência;
- próxima etapa: modelo lógico de dados.

## 2026-10-03 — Documento 21: Modelo Lógico de Dados

### Adicionado

- `docs/architecture/21-modelo-logico-dados.md`.

### Refinamento do Documento 20

- a relação Study ↔ Report foi refinada de 1:N para N:M por `StudyReportLink`, preservando o caso predominante de múltiplos Reports por Study e suportando Reports que documentem múltiplos Studies.

### Decisões lógicas

- Question terá hierarquia por autorreferência;
- Investigation poderá vincular múltiplas Questions via `InvestigationQuestion`;
- Concept foi previsto para normalização semântica, sem fixar vocabulário nesta fase;
- Outcome será entidade reutilizável;
- SearchHit preservará a ocorrência bruta de recuperação;
- deduplicação será auditável e reversível;
- identificadores externos de Study e Report serão aliases, não chaves primárias;
- Result exigirá Study e proveniência documental;
- transformações materiais gerarão `DerivationRecord`;
- RiskAssessment manterá julgamentos por domínio;
- SynthesisContribution materializará Result N:M Synthesis;
- ReviewFinding suportará síntese qualitativa e CERQual;
- CertaintyAssessment será vinculada explicitamente à unidade avaliada;
- Product agregará Investigation/Synthesis/Certainty por relações próprias;
- Ficha de Evidência será inicialmente tratada como `Product subtype`, decisão reversível;
- ProvenanceRecord será transversal;
- merges de identidade serão auditáveis e reversíveis;
- nenhuma decisão lógica fixa SGBD ou stack tecnológica.

### Próxima etapa

- validação arquitetural por casos de uso antes do modelo físico.

## 2026-10-03 — Documento 22: Validação Arquitetural por Casos de Uso

### Adicionado

- `docs/architecture/22-validacao-arquitetural-casos-uso.md`.

### Resultado da primeira bateria

- 15 cenários arquiteturais testados;
- 6 PASS;
- 7 PASS WITH REFINEMENT;
- 2 FAIL estruturais detectados antes da implementação física.

### Correções incorporadas ao Documento 21

- `ScreeningDecision` passou a suportar target tipado Report/Study;
- `StudyGroup` e `GroupComponent` foram adicionados;
- `SynthesisNode`, `SynthesisNodeMapping` e `SynthesisContrast` foram adicionados para NMA;
- `DiagnosticResultDetail` foi adicionado;
- `PredictionModel`, `PredictionModelIdentifier` e `PredictionModelStudyRole` foram adicionados;
- `FindingContribution` foi adicionado para síntese qualitativa;
- `ReportRelation` foi adicionado para correções/retrações e relações documentais;
- `InvestigationRelation` foi adicionado para updates/derivações;
- Product passou a apontar para versões específicas de Synthesis e Certainty;
- Synthesis passou a registrar origem e eventual Study externo fonte;
- Result passou a aceitar grupos estruturados e timepoint estruturado.

### Próxima etapa

- checagem de integridade entre Documentos 20–22 e fechamento do modelo lógico candidato.

## 2026-10-03 — Documento 23: Checagem de Integridade do Modelo de Dados

### Adicionado

- `docs/architecture/23-checagem-integridade-modelo-dados.md`.

### Resultado

- Documentos 20–22 verificados contra os protocolos metodológicos 13–15;
- separações Study/Report/Result, Risk of Bias/Certainty e Synthesis/Product preservadas;
- proveniência e versionamento considerados suficientes para evolução arquitetural;
- métodos especializados de NMA, diagnóstico, predição e qualitativos cobertos após refinamentos;
- `ApplicabilityAssessment — OES-AP` reservado no modelo lógico sem impor categorias ou score antes da formalização metodológica.

### Gate

- **GATE F2-A — Modelo Lógico Candidato: APROVADO**.

### Autorizado

- elaboração de primeiro desenho físico candidato;
- comparação de alternativas relacionais, documentais, grafo e híbridas.

### Ainda não autorizado

- schema definitivo;
- stack tecnológica definitiva;
- automação ampla;
- cristalização de aplicabilidade, produtos ou monitoramento ainda não formalizados.

### Próxima etapa

- alternativas arquiteturais e primeiro desenho físico candidato.

## 2026-10-03 — Documentos 24–25: Persistência e desenho físico candidato

### Adicionado

- `docs/architecture/24-alternativas-arquiteturais-persistencia.md`;
- `docs/architecture/25-primeiro-desenho-fisico-candidato.md`.

### Arquitetura candidata

- **OES-H1:** núcleo relacional canônico + extensões documentais controladas + object storage + projeções opcionais;
- bancos documentais e de grafo permanecem alternativas/projeções especializadas, não fontes paralelas de verdade nesta fase;
- PostgreSQL foi adotado apenas como referência de prova arquitetural por combinar constraints relacionais e JSONB, sem decisão definitiva de stack.

### Desenho físico candidato

- **OES-P1:** registry global de entidades e versões + entidades tipadas + tabelas associativas + JSONB controlado + artifact metadata + dependency projection;
- `core.entity` fornece identidade estável;
- `core.entity_version` fornece FK real para versões e elimina a necessidade de referências polimórficas sem integridade;
- provenance aponta para versões concretas;
- object storage mantém bytes fora das tabelas de domínio;
- `dependency_edge` é projeção derivada, não fonte primária;
- JSONB não poderá substituir relações que exigem FK.

### Próxima etapa

- PoC-S1 do schema mínimo para validar OES-P1.

## 2026-10-03 — PoC-S1: Schema mínimo e validação estática

### Adicionado

- `database/poc-s1.sql`;
- `database/poc-s1-smoke.sql`;
- `database/README.md`;
- `docs/architecture/26-poc-s1-validacao.md`.

### Validação estática do schema

- 32 tabelas;
- 5 views;
- 63 referências;
- nenhuma referência a tabela inexistente;
- nenhuma tabela CREATE duplicada;
- parênteses e bloco BEGIN/COMMIT balanceados.

### Validação estática do smoke test

- 30 statements INSERT;
- 30 alvos de INSERT válidos;
- nenhuma tabela/view ausente em FROM/JOIN;
- 101 UUIDs bem formados;
- CTE recursiva de lineage presente;
- ROLLBACK final presente.

### Limitação

- o ambiente de execução não possui PostgreSQL, psql, initdb, Docker ou Podman; portanto o DDL ainda não foi executado contra um servidor real.

### Gate

- **GATE F2-B — Execução da PoC-S1 em PostgreSQL: PENDENTE**.

### Próxima etapa permitida

- plano de testes F2-B;
- política de identidade/versionamento;
- política de proveniência;
- sem promoção do schema ou stack.

## 2026-10-03 — Trilha B: F2-B, identidade/versionamento e provenance

### Adicionado

- `docs/architecture/27-plano-testes-gate-f2b.md`;
- `docs/architecture/28-politica-identidade-versionamento.md`;
- `docs/architecture/29-politica-proveniencia-lineage.md`.

### Hardening da PoC-S1

- `core.entity_version.supersedes_version_uuid` passou a possuir FK composta que garante supersessão dentro da mesma entity;
- função `core.assert_entity_type()` adicionada com delimitador PL/pgSQL explícito;
- 9 triggers garantem compatibilidade entre registry `entity_type` e tabelas de subtipo;
- `provenance.record` passou a suportar estado, supersessão, invalidação e motivo sem UPDATE destrutivo;
- validação estática atual: 32 tabelas, 5 views, 64 REFERENCES, 9 triggers e zero referências a tabelas ausentes.

### Política

- identidade estável e versão separada;
- IDs externos permanecem aliases;
- histórico não será sobrescrito;
- provenance é dado de primeira classe;
- dependency_edge permanece projeção derivada;
- plano F2-B define 14 grupos de teste, incluindo constraints, versionamento, lineage, rollback e reconstrução do zero.

### Próxima etapa

- política de migrações;
- extensão controlada da PoC para Search/Screening/RiskAssessment;
- F2-B continua pendente de PostgreSQL real.

## 2026-10-03 — Política de migrações e PoC-S2

### Adicionado

- `docs/architecture/30-politica-migracoes.md`;
- `database/002_poc_s2_search_screening_risk.sql`;
- `docs/architecture/31-poc-s2-validacao.md`.

### Política de migrações

- `poc-s1.sql` passa a funcionar como baseline experimental;
- extensões posteriores devem preferir migrações incrementais;
- adotado padrão expand–migrate–contract;
- migrações técnicas não podem alterar significado científico silenciosamente;
- projection rebuild é separado de migration canônica;
- migration ledger permanece requisito antes de ambiente persistente.

### PoC-S2

- adicionados Search, SearchHit, DedupCluster e ScreeningDecision;
- adicionados RiskAssessment, RiskAssessmentVersion e RiskAssessmentDomain;
- Screening target limitado a Report/Study;
- Risk target limitado a Study/Result/Report;
- exclusão em screening exige motivo;
- SearchHit permanece preservado após deduplicação.

### Validação estática

- 7 novas tabelas;
- 17 REFERENCES;
- 3 triggers;
- 2 funções PL/pgSQL;
- zero referências ausentes considerando baseline + migration;
- transação, parênteses e dollar tags balanceados.

### Gate F2-B

- plano ampliado de T01–T14 para **T01–T19**;
- próxima etapa prioritária: execução real em PostgreSQL descartável;
- expansões relevantes adicionais do schema ficam suspensas até essa execução.



## 2026-10-04 — GATE F2-B: execução física integral

### Adicionado

- `database/003_poc_s3_provenance_guard.sql`;
- `database/f2b-fixtures.sql`;
- `database/f2b-tests.sql`;
- `database/f2b-rebuild-check.sql`;
- `docs/architecture/F2B_Test_Run_2026-10-04_37187885839.md`;
- `docs/architecture/32-resultado-gate-f2b.md`.

### Execução

- GitHub Actions run **37187885839**;
- commit testado `de168908d8fe311e64c07937dc70df36af39d910`;
- PostgreSQL **18.6**;
- 39 tabelas e 5 views confirmadas;
- **T01–T19 PASS**;
- rebuild do zero aprovado;
- reaplicação acidental de migration detectada;
- artifact **11297272424**;
- artifact digest `sha256:5381605d34064f95a2d4444e34d275b8c89ceb28a19cc915db104da9362c1d7c`.

### Hardening adicional

- mutations materiais de `provenance.record` passaram a ser bloqueadas;
- correções de provenance são history-preserving por supersessão;
- harness T09 foi corrigido para evitar colisão artificial de `version_no`;
- bloqueio de CI causado por concurrency foi removido para permitir a execução final independente.

### Gate

> **GATE F2-B — PASS**

### Decisão arquitetural

- OES-P1 é mantido como **candidato físico validado no escopo do F2-B**;
- PostgreSQL permanece referência validada de PoC, não stack definitiva;
- não ocorre promoção automática para schema final;
- próxima etapa: **Revisão de Promoção Arquitetural Pós-F2-B** frente aos 15 critérios do Documento 25.


## 2026-10-04 — Revisão de promoção arquitetural pós-F2-B

### Adicionado

- `docs/architecture/33-revisao-promocao-pos-f2b.md`.

### Avaliação dos 15 critérios do Documento 25

- **7 VALIDADO**;
- **5 PARCIALMENTE VALIDADO**;
- **3 NÃO VALIDADO**;
- **0 FORA DO ESCOPO IMEDIATO**.

### Decisão

- OES-P1 **não é promovido** a schema definitivo;
- OES-P1 permanece candidato físico validado;
- OES-H1 permanece arquitetura candidata preferencial;
- PostgreSQL permanece referência de implementação validada para PoC;
- requisitos de produção são mantidos separados dos critérios de adequação arquitetural.

### Plano mínimo restante

- **PoC-S4:** multiplicidade Study/Report, síntese multiestudo e retração/impact analysis;
- **PoC-S5:** NMA, predição e qualitativa/CERQual.

### Próxima etapa

- PoC-S4, limitada aos critérios 4, 5, 7, 14 e 15.


## 2026-10-04 — PoC-S4: multiplicidade, síntese multiestudo e retração

### Adicionado

- `docs/architecture/34-plano-poc-s4.md`;
- `database/004_poc_s4_report_relation_impact.sql`;
- `database/s4-fixtures.sql`;
- `database/s4-tests.sql`;
- `database/s4-rebuild-check.sql`;
- `.github/workflows/validate-s4.yml`;
- `docs/architecture/35-resultado-poc-s4.md`.

### Execução

- GitHub Actions run **37188934837**;
- PostgreSQL **18.6**;
- **S4-T01–T15 PASS**;
- rebuild do zero aprovado;
- artifact **11298153474**;
- digest `sha256:c37a2a57bc6b039461324576b06aa4c88f401773ca83dddfa5f9d3cae583cab5`.

### Critérios promovidos

- 4 — Study com múltiplos Reports: VALIDADO;
- 5 — Report com múltiplos Studies: VALIDADO;
- 7 — síntese quantitativa: VALIDADO;
- 14 — retração e impact analysis: VALIDADO.

### Matriz atual

- 11 VALIDADO;
- 1 PARCIALMENTE VALIDADO;
- 3 NÃO VALIDADO.

### Próxima etapa

- PoC-S5 — NMA, PredictionModel e Qualitativa/CERQual.


## 2026-10-04 — PoC-S5 e fechamento da Fase 2

### Adicionado

- `docs/architecture/36-plano-poc-s5.md`;
- `database/005_poc_s5_specialized_methods.sql`;
- `database/s5-fixtures.sql`;
- `database/s5-tests.sql`;
- `database/s5-rebuild-check.sql`;
- `.github/workflows/validate-s5.yml`;
- `docs/architecture/37-resultado-poc-s5.md`;
- `docs/architecture/38-decisao-promocao-fechamento-fase2.md`.

### Execução

- GitHub Actions run **37189646452**;
- PostgreSQL **18.6**;
- regressão F2-B: PASS;
- regressão S4: PASS;
- **S5-T01–T17 PASS**;
- rebuild do zero: PASS;
- artifact **11297653844**;
- digest `sha256:ba8aed9373dfde8c5ee14c67f91084b2158c3b76bc98560fbc5a22555b133719`.

### Critérios promovidos

- 8 — NMA: VALIDADO;
- 9 — predição: VALIDADO;
- 10 — qualitativa/CERQual: VALIDADO;
- 15 — lineage completo: VALIDADO.

### Matriz final

- **15 VALIDADO**;
- **0 PARCIALMENTE VALIDADO**;
- **0 NÃO VALIDADO**.

### Decisão

- OES-P1 promovido a **baseline arquitetural da Fase 2**;
- OES-H1 preservado como arquitetura de referência;
- PostgreSQL permanece implementação de referência validada, não stack definitiva de produção;
- **Fase 2 encerrada no nível de baseline arquitetural**;
- transição autorizada para **Fase 3 — Produtos do Observatório**.


## 2026-10-04 — Fase 3: taxonomia e arquitetura dos produtos

### Adicionado

- `docs/products/40-taxonomia-arquitetura-produtos.md`.

### Decisões estruturais

- taxonomia inicial com nove produtos;
- Evidence Scan, Resposta, Ficha, Síntese Rápida e Revisão vinculados a N0–N4;
- Mapa e Overview como produtos analíticos transversais;
- Monitor e Alerta como produtos de manutenção, sem criação de N5;
- Ficha de Evidência definida como unidade persistente central preferencial para perguntas focais reutilizáveis;
- separação entre estado editorial, atualidade da evidência e estado científico;
- data de corte obrigatória para produtos com conclusão científica;
- certainty não será simulada quando não formalmente avaliada;
- ausência de evidência permanece distinta de certeza muito baixa;
- evidência, interpretação, aplicabilidade e eventual recomendação permanecem separadas;
- alterações materiais geram ProductVersion sem sobrescrita histórica;
- templates individuais serão criados somente após a especificação do produto.

### Próxima etapa

- especificação individual da **Ficha de Evidência**.


## 2026-10-04 — Fase 3: especificação da Ficha de Evidência

### Adicionado

- `docs/products/41-especificacao-ficha-evidencia.md`.

### Decisões consolidadas

- Ficha de Evidência confirmada como unidade persistente central preferencial para perguntas focais reutilizáveis;
- Ficha permanece `Product subtype`, sem duplicar entidades científicas;
- uma Investigation principal é obrigatória;
- Syntheses e Certainty Assessments utilizados devem ser vinculados por versão concreta;
- certainty não será agregada artificialmente no nível global da Ficha;
- conclusão deverá ser calibrada à magnitude, incerteza e certainty;
- segurança/danos permanecem separados quando aplicáveis;
- aplicabilidade permanece descritiva até formalização metodológica própria;
- Ficha não produz recomendação normativa;
- publicação exige gate científico mínimo;
- versão publicada não é sobrescrita silenciosamente.

### Lacunas físicas identificadas

- estado de atualidade separado do estado editorial;
- múltiplas classes de mudança por ProductVersion;
- relações explícitas Product → Product;
- ApplicabilityAssessment ainda não operacionalizado;
- registro específico do gate de revisão/publicação.

### Próxima etapa

Definir o **Contrato de Dados da Ficha de Evidência** e decidir quais lacunas exigem migration antes do template operacional.


## 2026-10-04 — Fase 3: contrato de dados e gate físico da Ficha

### Adicionado

- `docs/products/42-contrato-dados-ficha-evidencia.md`;
- `database/006_product_evidence_sheet_contract.sql`;
- `database/f3-evidence-sheet-fixtures.sql`;
- `database/f3-evidence-sheet-tests.sql`;
- `database/f3-evidence-sheet-rebuild-check.sql`;
- `docs/products/43-resultado-validacao-contrato-ficha.md`.

### Validação

- run **37191456703**;
- PostgreSQL **18.6**;
- F3-FE-T01–T17 PASS;
- regressões F2-B/S4/S5 PASS;
- rebuild PASS;
- artifact **11299032774**;
- digest `sha256:2e3508b0d876e13e2f6efb367da8e8b308c943560e3d5e978fa293a8a4f851c1`.

### Decisões

- atualidade possui histórico próprio;
- classes de mudança são múltiplas;
- revisão humana é auditável;
- publication gate é avaliativo e explícito;
- ProductRelation permanece adiada;
- ApplicabilityAssessment formal permanece adiado;
- próxima etapa: EvidenceSheetView.


## 2026-10-04 — Fase 3: EvidenceSheetView

### Adicionado

- `docs/products/44-evidence-sheet-view.md`;
- `database/007_evidence_sheet_view.sql`;
- `database/f3-evidence-sheet-view-tests.sql`;
- `database/f3-evidence-sheet-view-rebuild-check.sql`;
- `docs/products/45-resultado-validacao-evidence-sheet-view.md`.

### Validação

- run **37191973078**;
- PostgreSQL **18.6**;
- F3-VIEW-T01–T16 PASS;
- regressões F2-B/S4/S5/Ficha PASS;
- rebuild PASS;
- artifact **11298729618**;
- digest `sha256:d3e53b35bccf3a89e5ee8621ff2d3fc5501d56b56e4a22b5aa8993e9897cbef9`.

### Decisões

- EvidenceSheetView é projeção JSONB derivada, não fonte canônica;
- schema de renderização inicial: `oes.evidence_sheet_view/0.1`;
- a função respeita versões concretas vinculadas ao ProductVersion;
- não recalcula ciência, certainty, Risk of Bias ou recomendação;
- referências são derivadas de ResultSource;
- projeção é determinística;
- migration 007 é idempotente por desenho;
- próxima etapa: especificação do template operacional da Ficha.


## 2026-10-04 — Fase 3: Template Operacional da Ficha de Evidência

### Adicionado

- `docs/products/46-especificacao-template-ficha-evidencia.md`;
- `templates/evidence-sheet.md`;
- `templates/evidence-sheet-presentation-map.json`;
- `scripts/render_evidence_sheet_reference.py`;
- `scripts/validate_evidence_sheet_render.py`;
- `docs/products/47-resultado-validacao-template-ficha.md`.

### Validação

- run final **37196822297**;
- PostgreSQL **18.6**;
- EvidenceSheetView exportado diretamente do banco;
- render Markdown de referência: PASS;
- F3-TEMPLATE: PASS;
- regressões F2-B/S4/S5/Ficha/View: PASS;
- rebuild até migration 007: PASS;
- artifact **11300953823**;
- digest `sha256:99a1c851678ab5ba005517f793518e13ac708bfea32f756c668135a19b47d09b`.

### Decisões

- template inicial aceito como `oes.evidence_sheet.template/0.1`;
- input científico exclusivo: `oes.evidence_sheet_view/0.1`;
- campos artificiais `display.*` foram removidos;
- traduções de enums foram desacopladas em mapa de apresentação;
- renderer Python é implementação de referência, não escolha de engine de produção;
- o template não calcula nem decide ciência;
- próxima etapa: validação científica ponta a ponta da Ficha com caso real.


## 2026-10-04 — Fase 3: início da validação científica com caso real

### Adicionado

- `docs/products/48-caso-real-01-dcbti-protocolo-n2.md`.

### Caso selecionado

Pergunta N2 focal sobre dCBT-I totalmente automatizada em adultos com insônia, comparada a educação digital sobre sono/higiene do sono, com gravidade da insônia pós-tratamento como desfecho principal.

### Decisões

- primeiro caso real deve validar a cadeia científica completa da Ficha;
- desenho principal: RCTs;
- sínteses recentes poderão ser adotadas criticamente quando aderentes;
- comparador será aplicado principalmente na elegibilidade para preservar sensibilidade da busca;
- data de corte: 4 de outubro de 2026;
- próxima etapa: execução formal da busca N2 e início da triagem.


## 2026-10-04 — Caso Real 01: appraisal, síntese e reconciliação arquitetural

### Adicionado

- Documentos 49–57 do Caso Real 01;
- `database/008_evidence_sheet_provenance_references.sql`;
- `database/009_evidence_sheet_view_evidence_counts.sql`;
- `database/f3-provenance-reference-tests.sql`;
- `database/f3-provenance-reference-rebuild-check.sql`.

### Científico

- Hwang 2025 selecionada como síntese-base comparador-específica;
- ROBIS global OES: unclear risk of bias;
- quatro RCTs decisivos avaliados por RoB 2: algumas preocupações;
- atualização N2 mantém direção favorável, com magnitude variável;
- nova meta-análise OES não executada;
- GRADE provisório do desfecho principal: moderada;
- publicação bloqueada até revisão humana.

### Arquitetural

- síntese externa adotada separada da atualização narrativa OES;
- referências da Ficha passam a ser provenance-aware;
- EvidenceSheetView expõe contagens por `study_type`;
- conflito de duas migrations 008 e dois Documentos 55 foi reconciliado;
- sequência canônica passa a 007 → 008 provenance → 009 counts.

### Validação

- run **37212250256**: PASS;
- F3-PROV-T01–T06 PASS;
- F3-VIEW-T17 PASS;
- F3-TEMPLATE PASS;
- rebuild até migration 009 PASS;
- artifact **11306779147**;
- digest `sha256:c0347d27ab8e42ca2e4eaf79db33c1bc234e831d31f53e79cd1f5d44a3ed0aca`.


## 2026-10-04 — Caso Real 01: validação ponta a ponta em pré-publicação

### Adicionado

- `database/f3-real-case-01-dcbti.sql`;
- `database/f3-real-case-01-tests.sql`;
- `database/f3-real-case-01-rebuild-check.sql`;
- `docs/products/58-resultado-validacao-ponta-a-ponta-caso-real-01.md`.

### Resultado

- run **37213165321**: PASS;
- RC01-T01–T10 PASS;
- preview Markdown real: PASS;
- GRADE provisório moderado preservado;
- Syntheses source/primary/corroborative preservadas;
- meta-análise externa explicitamente não recalculada pelo OES;
- publication gate corretamente bloqueado;
- `MISSING_APPROVED_REVIEW` preservado;
- ausência de publication_date preservada;
- nenhum review humano aprovado foi fabricado;
- rebuild through migration 009: PASS;
- artifact **11307386757**;
- digest `sha256:78b143a5def1b79d280736fb9b8415464621082c41b5964381db5ed143617fa5`.

### Próxima etapa

Gate de Revisão Humana do Caso Real 01.


## 2026-10-04 — Caso Real 01: materialização end-to-end e pacote de revisão humana

### Adicionado

- `database/f3-real-case-01-dcbti.sql`;
- `database/f3-real-case-01-tests.sql`;
- `database/f3-real-case-01-rebuild-check.sql`;
- `docs/products/59-caso-real-01-pacote-revisao-humana.md`.

### Validação

- GitHub Actions run **37213165321**;
- PostgreSQL **18.6**;
- RC01-T01–T10 PASS;
- preview real `under_review`: PASS;
- publication gate bloqueado por ausência de revisão humana e publication_date: PASS;
- F2-B/S4/S5/F3-FE/F3-VIEW/F3-PROV/F3-TEMPLATE: PASS;
- rebuild through migration 009: PASS;
- artifact **11307386757**;
- digest `sha256:78b143a5def1b79d280736fb9b8415464621082c41b5964381db5ed143617fa5`.

### Decisões

- o Caso Real 01 pode ser representado sem nova migration;
- meta-análise externa adotada permanece explicitamente não recalculada pelo OES;
- atualização OES permanece narrativa e não pooled;
- GRADE permanece provisório/moderado;
- Ficha permanece `under_review`;
- publication gate deve continuar bloqueado até revisão humana real;
- pacote de revisão humana preparado no Documento 59.


## 2026-10-04 — Caso Real 01: validação técnica do Gate de Revisão Humana

### Adicionado

- `docs/products/60-caso-real-01-validacao-tecnica-gate-revisao-humana.md`;
- `database/f3-human-review-gate-tests.sql`.

### Validação

- GitHub Actions run **37213717492**: PASS;
- HRG-T01–T06: PASS;
- RC01-T01–T10: PASS;
- F3-FE/F3-VIEW/F3-PROV/F3-TEMPLATE: PASS;
- rebuild through migration 009: PASS;
- artifact **11306934256**;
- digest `sha256:81578896ae97f582bd3029c4f276303e0208067b0cdcf053b0bb46f764b3a51f`.

### Semântica validada

- `revise` não satisfaz a exigência de aprovação;
- `rejected` cria bloqueio explícito;
- aprovação concorrente não supera rejeição ativa;
- `approved` sem `publication_date` permanece não publicável;
- somente após resolução dos bloqueios e preenchimento dos demais requisitos o gate pode retornar `publishable=true`;
- todos os review records sintéticos foram executados em transação com `ROLLBACK`.

### Estado real

- nenhuma revisão humana real foi registrada;
- a Ficha continua `under_review`;
- `publishable=false`;
- próxima dependência: revisão humana real usando o Documento 59.


## 2026-10-04 — Modelo de garantia A0–A3 e avanço do Caso Real 01 para A1

### Governança

- criado `docs/governance/04-governanca-garantia-revisao.md`;
- separadas três funções:
  - AI methodological verification;
  - owner governance approval;
  - expert independent review;
- definido assurance derivado A0–A3;
- N2 padrão pode publicar em A2 com disclosure explícito de ausência de expert review;
- N3/N4 preservam requisitos de expertise qualificada.

### Arquitetura

- migration 010: `product.assurance_record` e publication gate A2/A3;
- migration 011: EvidenceSheetView consciente de assurance;
- template da Ficha evoluído para `oes.evidence_sheet.template/0.2`;
- adicionados `templates/ai-methodological-verification.md` e `templates/owner-governance-approval.md`.

### Validação do modelo

Documento 62:

- run **37225407890**: PASS;
- AG-T01–T07: PASS;
- AV-T01–T02: PASS na baseline de validação;
- rebuild through migration 011: PASS.

### Caso Real 01

- Documento 63: primeira verificação adversarial = **REVISE**;
- corrigida premissa incorreta de que Somzz havia sido incluído no pooling Hwang apenas por constar nas referências;
- ROBIS Domain 2 corrigido;
- Somzz tratado como estudo de atualização pós-cutoff;
- Documentos/dataset dependentes corrigidos;
- Documento 64: segunda verificação adversarial = **PASSED**;
- assurance record histórico REVISE preservado como superseded;
- assurance record PASSED ativo;
- Caso Real 01 avançou para **A1**.

### Evidência de execução A1

- run **37226199396**: PASS;
- RC01-T01–T10: PASS;
- AG-T01–T07: PASS;
- AV-T01–T02: PASS;
- F3-TEMPLATE: PASS;
- rebuild through migration 011: PASS;
- artifact **11311923205**;
- digest `sha256:4450a1eb9cd4e46012b8fecf55fa132a7b13e80af0472a10eaf8d859d12aeeb6`.

### Próxima etapa

Documento 65 registra o PASS do estado A1. Documento 66 foi preparado para a decisão explícita de governança do proprietário. Nenhuma owner approval foi inferida de mensagens anteriores.

## 2026-10-04 — Caso Real 01: aprovação do proprietário, A2 e publicação

### Decisão de governança

- Documento 66: decisão explícita do proprietário = **APPROVED**;
- owner approval registrado separadamente de qualquer julgamento metodológico especializado;
- ausência de expert independent review preservada;
- A2 não é apresentado como A3.

### Materialização

- `owner_governance_approval = approved`;
- assurance derivado: **A2**;
- `publication_date = 2026-10-04`;
- estado editorial: `published`;
- `publishable=true`;
- `NO_EXPERT_INDEPENDENT_REVIEW` permanece como warning explícito.

### Auditoria da validação

- run **37228886260**: FAIL por asserção antiga de renderização ainda vinculada a preview bloqueado;
- run **37228948598**: FAIL por asserção antiga de rebuild ainda vinculada a A1;
- as duas inconsistências de teste foram corrigidas sem relaxamento do publication gate;
- run final **37229070210**: **PASS**.

### Evidência final

- commit validado `9c0257172ad916a13cbb66648bb68621c8b21b1f`;
- regressões F2-B/S4/S5: PASS;
- F3 Evidence Sheet / provenance / template: PASS;
- RC01-T01–T10: PASS;
- AG-T01–T07: PASS;
- AV-T01–T02: PASS;
- idempotência e rebuild through migration 011: PASS;
- artifact **11313491459**;
- digest `sha256:81529675c16d85fe28991f7abe3b9594bdc1e99cbcbc3226cb8e3dc0f3b3c1a6`.

### Documento de fechamento

- `docs/products/67-caso-real-01-resultado-validacao-a2-publicacao.md`.

### Próxima etapa

- iniciar a especificação científica e funcional da **Resposta de Evidência — N1**, conforme ordem recomendada no Documento 40.

## 2026-10-05 — Resposta de Evidência N1: contrato e validação técnica

### Documentação

- Documento 68: especificação científica e funcional da Resposta de Evidência N1;
- Documento 69: revisão de coerência e decisão arquitetural inicial;
- Documento 70: contrato de dados N1;
- Documento 71: resultado da validação técnica = **PASS**.

### Arquitetura

- Resposta de Evidência modelada como Product subtype sobre OES-P1;
- nenhuma nova tabela ou coluna necessária;
- Synthesis e CertaintyAssessment permanecem condicionais;
- provenance direta ProductVersion → ReportVersion validada para fonte decisiva;
- publication gate N1 específico;
- EvidenceResponseView própria;
- assurance A0–A3 generalizado por função transversal, com wrapper compatível para Evidence Sheet.

### Implementação

- migration `012_evidence_response_contract.sql`;
- fixture `f3-evidence-response-fixtures.sql`;
- testes `f3-evidence-response-tests.sql`;
- rebuild check `f3-evidence-response-rebuild-check.sql`.

### Validação

- run **37356428107**: **PASS**;
- commit validado `a8f9042e41177b670c15c7f0782465e2b6c73bb4`;
- artifact **11364184531**;
- ER-T01–T14: PASS;
- F2-B/S4/S5: PASS;
- trilha F3 Evidence Sheet/N2: PASS;
- Caso Real 01: PASS;
- rebuild through migration 012: PASS.

### Próxima etapa

- formalizar o contrato de renderização **EvidenceResponseView**;
- somente depois criar template operacional N1 e validar com caso real.

## 2026-10-05 — Caso Real N1-01: A2 e publicação

### Decisão de governança

- Documento 84: decisão explícita do proprietário = **APPROVED**;
- `owner_governance_approval = approved`;
- owner approval permanece distinto de expert independent review;
- ausência de expert review preservada;
- A2 não é apresentado como A3.

### Materialização

- Product `OES-P-2026-000501`;
- ProductVersion corrente = 2;
- AI methodological verification = `passed`;
- owner governance approval = `approved`;
- `publication_date = 2026-10-05`;
- estado editorial = `published`;
- assurance = **A2**;
- `publishable=true`;
- `NO_EXPERT_INDEPENDENT_REVIEW` permanece warning explícito.

### Histórico metodológico preservado

- primeira verificação adversarial = **REVISE**;
- ProductVersion 1 preservada como `superseded`;
- ProductVersion 2 criada com correções materiais;
- segunda verificação adversarial = **PASSED**;
- certainty formal OES não foi criada;
- Synthesis permaneceu opcional em N1.

### Validação final

- run **37362554094**: **PASS**;
- commit validado `c00f4ec6dd7542074bd6c690db01bc752f0ccf6d`;
- artifact **11366543917**;
- digest `sha256:77c6c96c72e6d66a2412ffba999c6c7aa451b835396d3c175a3b850b0516dada`;
- RN1-T01–T12: PASS;
- RN1-R1-T01–T09: PASS;
- RN1-A1-T01–T09: PASS;
- RN1-A2-T01–T09: PASS;
- RN1-TEMPLATE-A2: PASS;
- regressões F2-B/S4/S5/N2: PASS;
- rebuild through migration 012: PASS.

### Documento de fechamento

- `docs/products/85-caso-real-n1-resultado-validacao-a2-publicacao.md`.

### Continuidade

- CP31 criado;
- próxima etapa: especificação científica e funcional do **Evidence Scan — N0**.

## 2026-10-05 — Evidence Scan N0: contrato técnico validado

### Especificação e arquitetura

- Documento 86 — especificação científica e funcional;
- Documento 87 — decisão arquitetural: reutilizar OES-P1;
- Documento 88 — contrato de dados;
- Documento 89 — validação técnica = **PASS**;
- Documento 90 — contrato de renderização.

### Implementação

- migration 013;
- EvidenceScanView `oes.evidence_scan_view/0.1`;
- publication gate N0;
- fixture sintética;
- testes ES-T01–T15.

### Decisões

- nenhuma nova tabela ou coluna;
- N0 permanece exploratório e não exaustivo;
- scan interno pode encerrar em A1;
- scan formal persistente exige A2;
- Synthesis/Certainty/RiskAssessment não são obrigatórios;
- exceção `insufficient` sem Report central é válida somente com Search rastreável;
- provenance permanece append-preserving.

### Validação final

- run **37366556793**, attempt 2: **success**;
- commit validado `a1aa98eec809f25add578ebf15ba6b40739d54ca`;
- artifact **11368729267**;
- digest `sha256:f734fceca49c384cf5671b81919d2991d54b2a167b03a420b2c4f19db42f4a3c`;
- ES-T01–T15 PASS;
- migration 013 idempotente;
- regressões F2-B/S4/S5/N1/N2 PASS;
- rebuild through migration 013 PASS.

### Continuidade

- CP32 criado;
- próxima etapa: template operacional do Evidence Scan N0.

## 2026-10-05 — Evidence Scan N0: caso real A1 e fechamento

### Renderização e template

- Documento 90 — contrato de renderização do EvidenceScanView;
- Documento 91 — especificação do template operacional;
- Documento 92 — validação do template = **PASS**;
- `templates/evidence-scan.md`;
- presentation map, renderer e validator específicos de N0;
- estados A2 formal, A1 interno e `search_only_insufficient` validados.

### Caso Real N0-01

Tema: chatbots GenAI/LLM para apoio à saúde mental.

- Documento 93 — protocolo;
- Documento 94 — busca exploratória e seleção;
- Documento 95 — síntese exploratória, maturity e routing;
- Documento 96 — validação A0 = **PASS**;
- Documento 97 — verificação metodológica adversarial = **PASSED**;
- Documento 98 — validação A1 e fechamento operacional = **PASS**.

Estado final:

- Product `OES-P-2026-000601`;
- assurance **A1**;
- `under_review`;
- `publication_date=NULL`;
- `publishable=false`;
- owner governance approval não realizada;
- expert independent review não realizada;
- maturity `partially_synthesized`;
- routing `N2`;
- reformulação da pergunta requerida;
- encerrado deliberadamente como artefato interno de roteamento.

### Validação final

- run **37382201584** = **success**;
- commit validado `eb503c571557b5b7078b6f148e9ca9c0651da2a4`;
- artifact **11374937122**;
- digest `sha256:be56277103192065dedf555423191d3d2f8fca149f7f568a6c8f54c0b67b8b18`;
- RN0-T01–T13 PASS;
- RN0-A1-T01–T08 PASS;
- RN0-TEMPLATE-A0/A1 PASS;
- regressões e rebuild PASS.

### Continuidade

- CP33 criado;
- próxima etapa: **Síntese Rápida de Evidências — N3**.

## 2026-10-05 — Síntese Rápida N3: contrato técnico validado

### Metodologia

- Documento 99 — especificação científica e funcional;
- Documento 100 — decisão arquitetural;
- Documento 101 — contrato de dados;
- Documento 102 — validação técnica = **PASS**.

### Arquitetura

- migration 014;
- `investigation.method_decision`;
- `investigation.quality_control_record`;
- RapidEvidenceSynthesisView `oes.rapid_evidence_synthesis_view/0.1`;
- publication gate N3.

### Governança

- N3 formal exige A3;
- A3 não substitui controles qualificados de etapa;
- IA não satisfaz human-qualified secondary verification;
- fixture A2 completa permanece não publicável;
- RS-T11 prova abertura do gate somente com qualified human controls + A3.

### Validação

- run **37384225722** = **success**;
- commit `44d50afa11d385ef26f56f860676859fb40d4f3c`;
- artifact **11375884187**;
- digest `sha256:1d880f2490142ba5fb4c0a815741a7aee01f74bb06b0b969fb352d6883443e78`;
- RS-T01–T15 PASS;
- F3-RS-T16 PASS;
- rebuild through migration 014 PASS;
- regressões N0/N1/N2/F2-B/S4/S5 PASS.

### Continuidade

- CP34 criado;
- próxima etapa: contrato de renderização N3.

## 2026-10-05 — Síntese Rápida N3: renderização/template validados

### Documentos

- Documento 103 — contrato de renderização;
- Documento 104 — especificação do template operacional;
- Documento 105 — resultado da validação do template = **PASS**.

### Artefatos

- `templates/rapid-evidence-synthesis.md`;
- `templates/rapid-evidence-synthesis-presentation-map.json`;
- `scripts/render_rapid_evidence_synthesis_reference.py`;
- `scripts/validate_rapid_evidence_synthesis_render.py`.

### Validação

- run **37384841089** = **success**;
- commit validado `da3a4a3d8d18d9ac951ab028fc4249d95e898989`;
- artifact **11378245039**;
- digest `sha256:b94c8b1d4a2428233c01ba7ea40d4b7e720fb1a7e5dc76863a406d2e9959247c`;
- F3-RS-TEMPLATE PASS;
- RS-T01–T15 PASS;
- N3 qualified-human-control gate PASS;
- rebuild through migration 014 PASS;
- regressões N0–N2/F2-B/S4/S5 PASS.

### Limite operacional

- publicação formal N3 continua proibida sem qualified human controls reais + A3;
- A3 simulado no validator é somente teste visual em memória;
- nenhum A3 falso foi persistido.

### Continuidade

- CP35 criado;
- próxima etapa: **Caso Real N3 experimental**.

## 2026-10-06 — Caso Real N3-01: encerramento experimental em A0

### Caso real

Tema: ambient AI scribes e carga de documentação clínica.

Documentos:

- 106 — protocolo;
- 107 — busca/seleção inicial;
- 108 — appraisal;
- 109 — síntese narrativa, GRADE experimental e SoF;
- 110 — validação técnica A0;
- 111 — primeira verificação adversarial = **REVISE**;
- 112 — busca suplementar corretiva;
- 113 — segunda verificação adversarial = **REVISE**;
- 114 — encerramento experimental controlado.

### ProductVersion 1

- A0 / under_review / non-publishable;
- RN3-T01–T16 PASS;
- primeira adversarial review = REVISE por coverage insuficiente.

### ProductVersion 2

- correção de search coverage;
- 3 Search records;
- 20 hits materializados;
- 34 screening decisions;
- 13 referências;
- conjunto causal, appraisals, syntheses e GRADE preservados;
- segunda adversarial review = REVISE.

### Bloqueio metodológico

- Documento 99 exige busca sistemática, reproduzível, documentada e proporcionalmente abrangente;
- padrão inicial N3 = pelo menos duas bases bibliográficas relevantes, salvo exceção defensável;
- PubMed foi executável;
- Europe PMC e OpenAlex direto não foram executáveis no runtime;
- buscas suplementares não equivaleram a segunda base;
- novos estudos elegíveis continuaram sendo localizados após a correção;
- ProductVersion 2 permanece **A0**;
- não criar ProductVersion 3 sem segunda base bibliográfica reproduzível.

### Validação final

- run **37413884319** = **success**;
- commit validado `f2ba21eaaa2d3c43a95ceb908dd0b097b8e9a1b4`;
- artifact **11389784878**;
- digest `sha256:c4b53864e60be656a1e3de9039b8480746bbeff8f9fcf5b76257989a47a73b58`;
- RN3-T01–T16 PASS;
- RN3-R1-T01–T10 PASS;
- RN3-ADV2-T01–T06 PASS;
- RN3-TEMPLATE-A0 PASS;
- rebuild through migration 014 PASS;
- regressões N0–N2/F2-B/S4/S5 PASS.

### Continuidade

- CP36 criado;
- próxima etapa: **Revisão de Evidências — N4**.

## 2026-10-06 — Revisão de Evidências N4: contrato técnico validado

### Documentos

- Documento 115 — Especificação Científica e Funcional;
- Documento 116 — Revisão de Coerência e Decisão Arquitetural;
- Documento 117 — Contrato de Dados;
- Documento 118 — Resultado da Validação Técnica = **PASS**.

### Arquitetura

- migration 015;
- nova tabela `investigation.reviewer_assignment`;
- extensão de `appraisal.assert_risk_target_type()` para aceitar `Synthesis` em appraisal ROB-ME;
- EvidenceReviewView `oes.evidence_review_view/0.1`;
- publication gate N4;
- Infrastructure Readiness Gate.

### Governança

- N4 formal exige A3 e controles humanos qualificados específicos do protocolo;
- A3 não substitui stage controls;
- IA não pode satisfazer reviewer assignment humano;
- uma única base bibliográfica não é suficiente para N4 formal;
- protocolo prospectivo obrigatório;
- search peer review, dupla seleção, dupla extração, dupla appraisal e dupla certainty são verificáveis pelo contrato;
- meta-analysis exige code/dataset + statistical review;
- Caso Real N4 formal permanece bloqueado na configuração atual do OES.

### Validação

- fixture formal sintética A3;
- ER4-T01–T25 PASS;
- rebuild through migration 015 PASS;
- regressões F2-B/S4/S5/N0/N1/N2/N3 PASS;
- run **37417796591** = **success**;
- commit validado `a255bf2a33b1cfba1214c7d9daaca234a7f6987e`;
- artifact **11391167525**;
- digest `sha256:d96eb2f8b5807587395a80d7ac7a8ee5b0cfc231c1c794d5508acc3aa7c9f55a`.

### Continuidade

- CP37 criado;
- próxima etapa: **contrato de renderização e template operacional da Revisão de Evidências N4**.

## 2026-10-06 — Revisão de Evidências N4: template/renderização validados

### Documentos

- Documento 119 — Contrato de Renderização da EvidenceReviewView;
- Documento 120 — Especificação do Template Operacional;
- Documento 121 — Resultado da Validação do Template/Renderização = **PASS**.

### Apresentação

- template `templates/evidence-review.md`;
- presentation map próprio;
- renderer neutro;
- validator positivo + cenário adversarial;
- `audit.synthetic_fixture` explícito;
- banner obrigatório de fixture sintética;
- readiness, ReviewerAssignments e stage controls visíveis;
- ROB-ME, reprodutibilidade e assurance visíveis.

### Invariante validada

- A3 não implica publication approval;
- cenário adversarial mantém A3 e `publishable=false`;
- render mostra gate N4 bloqueado e publication issue ativa;
- nenhum controle ausente é ocultado por assurance.

### Validação

- run **37418624629** = **success**;
- commit validado `4bd35271e94dfb05bf572fe76b49fa5c5af47bac`;
- artifact **11391724857**;
- digest `sha256:a2d0c3dc12758a14fc13a2ac4ca50a3868ac9ceeac615ec34c6b417ee37b44ba`;
- F3-ER4-TEMPLATE PASS;
- ER4-T01–T27 PASS;
- rebuild through migration 015 PASS;
- regressões N0–N3/F2-B/S4/S5 PASS.

### Continuidade

- CP38 criado;
- próxima etapa: **Caso Real N4 experimental — executar exclusivamente o Infrastructure Readiness Gate**;
- não iniciar busca N4 real se readiness for `not_ready`.

## 2026-10-06 — N4 Infrastructure Readiness Gate = NOT_READY

### Documento

- Documento 122 — Infrastructure Readiness Gate pré-caso real.

### Resultado

- cobertura bibliográfica = `not_ready`;
- equipe metodológica = `not_ready`;
- estatística = `ready_with_documented_conditions`;
- ferramentas/artefatos = `ready`;
- governança/A3 = `not_ready`;
- resultado agregado = **NOT_READY**.

### Decisão

- nenhum Caso Real N4 formal foi aberto;
- nenhuma busca definitiva N4 foi iniciada;
- IA não será usada para preencher papéis humanos ausentes;
- requisitos N4 não serão reduzidos para contornar limitações de infraestrutura;
- N4 permanece tecnicamente validado e operacionalmente deferido.

### Continuidade

- CP39 criado;
- próxima etapa: **especificação científica e funcional do Mapa de Evidências**.



## 2026-10-06 — CP40: contrato do Mapa consolidado

### Continuidade

- Freshness Gate entre o commit de criação do CP39 (`2ea0b53455bfc7bd10ce78a223436e19b04b4437`) e o HEAD pré-CP40 (`284f08c710847891785e740b9a1edb2fa6cc1143`) confirmou **7 commits à frente e 0 atrás**;
- Documentos 123–125 reconhecidos como avanço canônico pós-CP39;
- CP40 criado para eliminar a defasagem entre o checkpoint formal e o estado real do repositório.

### Mapa de Evidências

- Documento 123 — especificação científica e funcional;
- Documento 124 — revisão de coerência e decisão arquitetural inicial;
- Documento 125 — contrato de dados v0.1;
- schema especializado `mapping` definido com 7 estruturas;
- células, contagens, gaps e concentrações permanecem derivados;
- `database/016_evidence_map_contract.sql` autorizada;
- template/renderização proibidos até PASS técnico do contrato.

### Próxima etapa

- migration 016;
- fixture formal sintética;
- testes adversariais;
- rebuild/regressões;
- integração S5;
- PASS técnico;
- somente então contrato de renderização/template do Mapa.


## 2026-10-06 — Evidence Map contract technical PASS

### Implementação

- adicionada migration `database/016_evidence_map_contract.sql`;
- criado schema `mapping` com sete estruturas especializadas;
- implementada derivação de células, contagens e gaps;
- implementados publication gate e `EvidenceMapView`;
- adicionada fixture formal sintética e testes positivos/adversariais;
- integrada migration 016 ao S5 e ao rebuild do zero.

### Validação

- EM-T01–T22 PASS;
- migration 016 duplicate detection PASS;
- rebuild through migration 016 PASS;
- regressões N0–N4 PASS;
- workflow run **37464023391** = success;
- commit validado `9403f1a36bbcc2c486afa393146b528f72b7a08f`;
- artifact **11413512318**;
- digest `sha256:a531328905b4dba42fc249c92eaa8f2331e975ed9dfa418779e7523ae45f8d3a`.

### Documento

- criado Documento 126 — Resultado da Validação Técnica do Contrato do Mapa de Evidências.

### Próxima etapa

- contrato de renderização do EvidenceMapView;
- nenhum template foi criado antes do PASS técnico.


## 2026-10-06 — CP41

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP41.md`;
- PASS técnico do Mapa de Evidências consolidado;
- ponto de retomada movido para o Documento 127 — contrato de renderização do EvidenceMapView.


## 2026-10-06 — EvidenceMapView rendering contract

- criado Documento 127 — EvidenceMapView: Contrato de Renderização;
- formalizadas regras de apresentação para coverage, gap modes, counting unit, CellScope, drill-down, concentrações, classifications, assurance e publication gate;
- identificado **Projection Readiness Gate = NOT_READY para template**;
- extensões aditivas necessárias: synthetic fixture, conclusão, protocolo/codebook, reviewer/method controls, lineage/invalidation e references via Study–Report linkage;
- decisão: não reabrir migration 016; criar migration aditiva subsequente antes do template.


## 2026-10-06 — CP42

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP42.md`;
- contrato de renderização do Mapa consolidado no Documento 127;
- Projection Readiness Gate registrado como NOT_READY para template;
- retomada definida na migration aditiva da EvidenceMapView 0.1.


## 2026-10-06 — EvidenceMapView projection readiness PASS

- adicionada migration 017 — `017_evidence_map_view_rendering_readiness.sql`;
- criada `product.evidence_map_reference_reports()`;
- EvidenceMapView 0.1 ampliada com synthetic fixture, conclusão, protocolo/codebook, reviewer assignments, method controls, lineage/invalidation e references via Study–Report linkage;
- EMV-T01–T11 PASS;
- run **37466183355** = success;
- artifact **11414726018**;
- digest `sha256:44ee38666b3d502bae5936adb388cdd49660b0f763990eb23b00b2a01bd420c6`;
- rebuild through migration 017 PASS;
- Documento 128 criado;
- Projection Readiness Gate = **READY**.


## 2026-10-06 — CP43

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP43.md`;
- Projection Readiness Gate da EvidenceMapView consolidado como READY;
- retomada movida para a Especificação do Template Operacional do Mapa de Evidências.


## 2026-10-06 — Evidence Map presentation PASS

- criado Documento 129 — Especificação do Template Operacional;
- implementados template Markdown, presentation map, renderer e validator;
- primeiro run 37467276979 falhou apenas por asserção textual do validator sobre Markdown;
- validator corrigido sem alteração científica;
- run final **37467388595** = success;
- artifact **11415721992**;
- digest `sha256:889f31280259bf1f90439957d12652567d0a3542a465c379623d3810840b7afe`;
- formal fixture, A3-blocked e apparent-gap presentation PASS;
- rebuild through migration 017 PASS;
- Documento 130 criado;
- camada de apresentação do Mapa = **PASS**.


## 2026-10-06 — CP44

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP44.md`;
- camada de apresentação do Mapa consolidada como PASS;
- retomada movida para o Readiness Gate pré-Caso Real, separando rota exploratória/non-exhaustive da rota formal systematic map/EGM.


## 2026-10-06 — Evidence Map real-case readiness

- criado Documento 131 — Readiness Gate Pré-Caso Real;
- rota exploratória/structured non-exhaustive = **READY_WITH_DOCUMENTED_CONDITIONS**;
- rota formal systematic map/EGM = **NOT_READY**;
- autorizado MAP-01 interno A1 sobre ambient AI scribes, reutilizando corpus N3-01;
- definido `descriptive_mapping_review + structured_non_exhaustive + apparent_only`;
- proibida alteração da assurance/conclusão do N3-01 ou fabricação de controles humanos;
- próxima etapa: protocolo MAP-01.


## 2026-10-06 — CP45

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP45.md`;
- readiness exploratório do Mapa = READY_WITH_DOCUMENTED_CONDITIONS;
- readiness formal systematic map/EGM = NOT_READY;
- MAP-01 autorizado como caso exploratório interno;
- retomada movida para o protocolo MAP-01.


## 2026-10-06 — MAP-01 pre-persistence design

- Documento 132 — protocolo MAP-01;
- Documento 133 — inventário formal: 5 Studies + 8 contextual Reports + 4 Syntheses = 17 MapItems;
- Documento 134 — codebook v0.1;
- 20 células previstas: 18 in_scope, 1 excluded_by_framework, 1 not_applicable;
- decisão arquitetural: reutilizar InvestigationVersion N3-01 como primary Investigation do Mapa;
- Search/Screening do N3 permanecem fontes canônicas e não serão duplicados.


## 2026-10-06 — CP46

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP46.md`;
- MAP-01 pré-especificado por protocolo, inventário e codebook;
- persistência ainda não iniciada no checkpoint;
- retomada na criação controlada do MAP-01.


## 2026-10-06 — STATE taxonomy correction

- corrigida referência residual em `STATE.md` que ainda indicava a camada de apresentação do Mapa como pendente;
- taxonomia atualizada para refletir corretamente que a próxima pendência da trilha do Mapa é concluir o Caso Real MAP-01;
- nenhuma decisão metodológica ou ponto de retomada foi alterado.


## 2026-10-06 — MAP-01 source-corpus architecture correction

- criado Documento 135;
- identificada incompatibilidade semântica em reutilizar diretamente a Investigation N3-01 como primary Investigation do MAP-01;
- decisão do CP46 sobre primary Investigation foi superada;
- MAP-01 terá Question/Investigation próprias;
- N3-01 será ligada como `source_corpus`;
- Search/Screening permanecerão canônicos na N3-01, sem duplicação;
- próxima etapa: migration 018 de suporte à herança de corpus na EvidenceMapView/publication gate.


## 2026-10-06 — CP47

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP47.md`;
- decisão do CP46 sobre primary Investigation do MAP-01 formalmente superada;
- MAP-01 terá Question/Investigation próprias;
- N3-01 será ligada como `source_corpus`;
- retomada definida na migration 018.


## 2026-10-06 — Evidence Map source-corpus PASS

- migration 018 implementada;
- EvidenceMapView passou a suportar `source_corpus` sem duplicação de Search/Screening;
- mapa não sistemático pode herdar Search do corpus fonte;
- systematic/formal map não pode usar `source_corpus` para contornar Search primária;
- EMVSC-T01–T05 PASS;
- run **37479566944** = success;
- artifact **11420063123**;
- digest `sha256:c7dc99be7781200e0ad603b0d03f9e90e3022ed7eafabd32be5138f41c29024b`;
- rebuild through migration 018 PASS;
- Documento 136 criado.


## 2026-10-06 — CP48

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP48.md`;
- suporte a `source_corpus` consolidado como PASS;
- migration 018 + EMVSC-T01–T05 + rebuild validados;
- retomada movida para a persistência real do MAP-01.


## 2026-10-06 — MAP-01 controlled closure

- persistido primeiro Caso Real do Mapa: `OES-P-2026-001401`;
- 17 MapItems, 67 assignments, 20 CellScope e 13 references;
- Question/Investigation próprias + N3-01 como `source_corpus`;
- MAP01-T01–T15 PASS em A0;
- AI methodological second pass = passed;
- assurance final = **A1**;
- nenhuma owner approval, expert review ou human verification fabricada;
- MAP01-A1-T01–T07 PASS;
- template ampliado com seção de investigações-fonte do corpus;
- MAP01-RENDER-A1 PASS;
- run **37487017809** = success;
- artifact **11423951911**;
- digest `sha256:ae81f09905853a395b0bf4ba03e5209938d1cb7e6175390531d117e49f0a46e8`;
- rebuild through migration 018 + MAP-01 A1 PASS;
- Documento 137 criado;
- MAP-01 encerrado como **A1 interno / não publicável**;
- próxima etapa da Fase 3: Overview de Revisões.


## 2026-10-06 — CP49

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP49.md`;
- MAP-01 consolidado como **A1 interno / não publicável**;
- run 37487017809 e rebuild completos em PASS;
- retomada movida para a Especificação Científica e Funcional do Overview de Revisões.


## 2026-10-06 — Overview of Reviews scientific specification

- criado Documento 138 — Especificação Científica e Funcional do Overview de Revisões;
- unidade analítica principal definida como systematic review;
- formal v0.1 limitado a reviews quantitativas de intervenções;
- ROBIS definido como default de risk of bias da review;
- overlap Study-level e política explícita de double counting tornados obrigatórios;
- CCA/pairwise overlap definidos como derivados, não verdades persistidas;
- supplemental primary studies excluídos do corpus analítico formal v0.1;
- formal Overview exige A3 + qualified human controls;
- próxima etapa: revisão de coerência e decisão arquitetural.


## 2026-10-06 — Overview architectural decision

- criado Documento 139 — Revisão de Coerência e Decisão Arquitetural do Overview de Revisões;
- systematic review permanece Study/StudyVersion no OES-P1;
- aprovada camada especializada `overview` com sete estruturas;
- Review×PrimaryStudy membership será verdade persistida de overlap;
- CCA/pairwise overlap/heatmaps serão derivados;
- eligibility e overlap disposition permanecerão separados;
- OutcomeEvidence será link/context, sem copiar Results;
- formal Overview = Investigation N4 + A3 + qualified human controls;
- rejeitadas entidades/tabelas paralelas de Review, Overview, ROBIS, GRADE, Search, Screening e métricas derivadas;
- próxima etapa: contrato de dados v0.1.


## 2026-10-06 — CP50

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP50.md`;
- especificação científica e arquitetura do Overview de Revisões consolidadas;
- nenhuma migration/template do Overview criada antes do contrato;
- retomada movida para o Contrato de Dados v0.1.


## 2026-10-06 — Overview data contract v0.1

- criado Documento 140 — Contrato de Dados v0.1 do Overview de Revisões;
- definidas sete estruturas especializadas no schema `overview`;
- Review × primary Study membership definida como verdade persistida;
- CCA/pairwise overlap mantidos como derivados;
- `include_all_deduplicate_outcomes` bloqueado para publicação formal v0.1;
- publication gate e `OverviewOfReviewsView` especificados;
- OV-T01–T33 definidos;
- template permanece proibido até PASS técnico;
- próxima etapa: migration 019 + fixture/testes.


## 2026-10-06 — CP51

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP51.md`;
- Contrato de Dados v0.1 do Overview consolidado;
- template segue embargado até PASS técnico;
- retomada movida para migration 019 + fixture + OV-T01–T33.


## 2026-10-06 — Continuity editorial cleanup after CP51

- referências históricas em `STATE.md` e `docs/products/README.md` foram qualificadas como marcos já superados, evitando leitura como instrução vigente;
- histórico CP39–CP50 em `archive/handoffs/oes/README.md` teve sequências literais `\n` convertidas em quebras de linha reais;
- nenhuma decisão metodológica, estado técnico ou ponto de retomada foi alterado;
- CP51 continua vigente;
- próxima etapa permanece: migration 019 + fixture formal + OV-T01–T33.


## 2026-10-06 — Overview migration 019 structural validation

- criada `database/019_overview_of_reviews_contract.sql`;
- migration 019 integrada ao baseline/rebuild S5;
- run **37500255586** = success;
- artifact **11429895618**;
- digest `sha256:385e4457936aa3dc435ee8d6b92c21382f4e9b80025cff5404c235c39e8508f6`;
- regressões N0–N4 + Evidence Map + MAP-01 = PASS;
- rebuild through migration 019 = PASS;
- ainda não constitui PASS técnico completo do Overview;
- template continua embargado.

## 2026-10-06 — CP52

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP52.md`;
- migration 019 consolidada como estruturalmente compatível;
- retomada movida para fixture formal + OV-T01–T33.


## 2026-10-06 — Overview technical contract PASS

- Documento 141 criado;
- migration 019 = PASS;
- fixture formal sintética A3 = PASS;
- 3 Reviews, 5 primary Studies e 9 memberships;
- CCA esperado 0,4 = PASS;
- OV-T01–T33 = PASS;
- `OverviewOfReviewsView` = PASS;
- regressões N0–N4 + Evidence Map + MAP-01 = PASS;
- rebuild com migration 019 + fixture = PASS;
- run **37502184404** = success;
- artifact **11430003081**;
- digest `sha256:94759585098f90d0227a3d4435056807c18e72af1e01a558e7a5dad3267afee3`;
- dois erros iniciais da fixture (UUID e rationale omitido) foram corrigidos sem alteração do contrato;
- embargo técnico de template encerrado;
- próxima etapa: contrato de renderização da `OverviewOfReviewsView`.


## 2026-10-06 — CP53

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP53.md`;
- contrato técnico do Overview consolidado em PASS;
- OV-T01–T33 + rebuild/regressões registrados;
- template ainda não criado;
- retomada movida para contrato de renderização e Projection Readiness Gate.


## 2026-10-06 — Overview render contract / Projection NOT_READY

- criado Documento 142 — contrato de renderização da `OverviewOfReviewsView`;
- renderer definido como read-only sobre a View;
- overlap/CCA/pairwise não podem ser recalculados pelo renderer;
- eligibility e overlap disposition devem permanecer distintas;
- ROBIS e certainty permanecem dimensões distintas;
- Projection Readiness Gate = **NOT_READY**;
- lacunas aditivas: method decisions completos, reviewer conflicts, QC payloads, search export metadata, selection/exclusions, Review Report lineage, OutcomeEvidence provenance e dependency/invalidation detail;
- migration 019 permanece fechada e não será reaberta;
- próxima etapa: migration 020 + OVR-T01–T12;
- template permanece proibido até novo gate READY.


## 2026-10-06 — CP54

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP54.md`;
- contrato de renderização do Overview consolidado;
- Projection Readiness = **NOT_READY**;
- migration 019 permanece fechada;
- retomada movida para migration 020 + OVR-T01–T12;
- template permanece proibido.


## 2026-10-06 — Overview projection readiness READY

- migration `020_overview_of_reviews_view_rendering_readiness.sql` implementada de forma aditiva;
- fixture do Overview ampliada com protocol deviation, audit lineage e Result provenance;
- `f3-overview-view-rendering-readiness-tests.sql` criado;
- OVR-T01–T12 = PASS;
- migration 020 idempotent reapply = PASS;
- rebuild through migration 020 = PASS;
- regressões N0–N4 + Evidence Map + MAP-01 + Overview technical contract = PASS;
- run **37503751486** = success;
- artifact **11430083884**;
- digest `sha256:f599426adb3afd5cc28066c00eb0de73c6d18dd734f622d58e9f0f5f9be418a5`;
- Documento 143 criado;
- Projection Readiness alterado de **NOT_READY** para **READY para especificação do template operacional**;
- migration 019 permanece fechada;
- próxima etapa: especificação formal do Template Operacional do Overview.


## 2026-10-06 — CP55

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP55.md`;
- Projection Readiness do Overview consolidado em **READY**;
- migration 020 + OVR-T01–T12 + rebuild/regressões registrados;
- próxima etapa movida para especificação formal do Template Operacional;
- nenhum template/renderer/validator criado antes desse marco.


## 2026-10-06 — Overview operational template specification

- criado Documento 144 — Especificação do Template Operacional do Overview de Revisões;
- ordem canônica de apresentação definida;
- renderer permanece read-only sobre `OverviewOfReviewsView`;
- Review ≠ Report e eligibility ≠ overlap disposition preservados;
- CCA/pairwise não serão recalculados;
- ROBIS, certainty e currentness permanecem dimensões separadas;
- global Overview certainty e indirect comparison informal permanecem proibidos;
- presentation map, renderer e validator especificados;
- cenários adversariais definidos;
- próxima etapa: implementação da camada de apresentação e integração S5.


## 2026-10-06 — CP56

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP56.md`;
- especificação do Template Operacional do Overview consolidada;
- implementação ainda não iniciada no checkpoint;
- retomada movida para template + presentation map + renderer + validator + integração S5.


## 2026-10-06 — Overview presentation layer PASS

- Documento 145 criado;
- `templates/overview-of-reviews.md` implementado;
- presentation map implementado;
- renderer read-only implementado;
- validator positivo + cenários adversariais implementado;
- integração S5 concluída;
- `F3-OVERVIEW-TEMPLATE validation PASS`;
- run **37506526884** = success;
- artifact **11431539311**;
- digest `sha256:4ddfff2d14f9b8892611199cdade932f7825d2615f76610518a63499c2a58770`;
- rebuild through migration 020 + Overview fixture = PASS;
- próxima etapa: readiness pré-caso real do Overview;
- Caso Real permanece bloqueado até esse gate.


## 2026-10-06 — CP57

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP57.md`;
- camada de apresentação do Overview v0.1 consolidada em PASS;
- Caso Real permanece bloqueado;
- retomada movida para readiness pré-caso real do Overview.


## 2026-10-06 — Overview pre-real-case readiness gate

- Documento 146 criado;
- infraestrutura técnica do Overview = READY;
- rota developmental interna A0/A1 = READY_WITH_DOCUMENTED_CONDITIONS;
- rota formal publicável A3 = NOT_READY;
- nenhum OVR-01 autorizado ainda;
- N3-01 poderá ser examinado apenas como corpus candidato;
- próxima etapa: qualificação de corpus antes de Product/Investigation real.


## 2026-10-06 — CP58

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP58.md`;
- readiness pré-caso real do Overview consolidado;
- rota developmental = READY_WITH_DOCUMENTED_CONDITIONS;
- rota formal = NOT_READY;
- nenhum OVR-01 aberto;
- retomada movida para qualificação do subconjunto secundário N3-01 como corpus candidato.


## 2026-10-06 — N3-01 corpus candidate rejected for OVR-01

- Documento 147 criado;
- Report 206 confirmado como systematic review elegível em princípio;
- Report 211 confirmado como rapid review e não reclassificado artificialmente;
- Reports 210/220 permanecem scoping/narrative e não elegíveis;
- somente uma systematic review inequivocamente compatível com o contrato v0.1;
- Review Studies, membership, review-level Results/Syntheses, ROBIS e certainty não estão materializados para 206/211;
- decisão do candidato = **UNSUITABLE**;
- nenhum OVR-01 criado;
- N3-01 permanece inalterado;
- próxima etapa: selecionar novo corpus candidato.


## 2026-10-06 — CP59

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP59.md`;
- primeiro corpus candidato OVR-01 encerrado como **UNSUITABLE**;
- nenhum Product/Investigation OVR-01 criado;
- N3-01 permanece inalterado;
- retomada movida para seleção e qualificação de novo corpus candidato.


## 2026-10-06 — dCBT-I corpus suitable with conditions for OVR-01

- Documento 148 criado;
- Hwang 2025 e Gao 2026 confirmadas como duas systematic reviews já materializadas no OES;
- Review-level ResultVersions e Syntheses externas distintas já existem;
- Hwang possui ROBIS AI-assisted draft;
- membership/overlap Hwang × Gao ainda não materializados;
- last-search date de Gao ainda não persistida;
- comparadores não são idênticos e não serão tratados como estimates intercambiáveis;
- corpus classificado **SUITABLE_WITH_CONDITIONS**;
- autorização limitada à preparação do protocolo developmental;
- ReviewItems/membership ainda bloqueados até fechamento das condições pré-persistência.


## 2026-10-06 — CP60

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP60.md`;
- corpus dCBT-I consolidado como **SUITABLE_WITH_CONDITIONS** para OVR-01 developmental;
- autorização limitada à preparação do protocolo;
- ReviewItems/membership permanecem bloqueados até fechamento das condições pré-persistência.


## 2026-10-06 — OVR-01 developmental protocol

- Documento 149 criado;
- pergunta review-level e eligibility definidas;
- discovery pré-persistência estruturado como não exaustivo;
- cutoff inicial = 2026-10-06;
- currentness definida por last-search date;
- overlap strategy inicial = `include_all_separate_estimates`;
- CCA/pairwise somente após membership reconciliada;
- Hwang/Gao permanecem com estimates separados por comparador;
- Nazari deverá ser screened prospectivamente;
- global certainty, indirect comparison e nova meta-analysis permanecem proibidos;
- C1–C12 definidos como condições pré-persistência;
- próxima etapa: fechar C1–C4.


## 2026-10-06 — CP61

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP61.md`;
- protocolo developmental OVR-01 dCBT-I consolidado;
- C1–C12 permanecem condições pré-persistência;
- nenhum Product/Investigation/ReviewItem/membership OVR-01 foi criado;
- retomada movida para fechamento de C1–C4.


## 2026-10-06 — OVR-01 C1–C4 review inventory

- Documento 150 criado;
- C1 — Gao study list = PASS;
- C2 — Gao last-search date = BLOCKED / NOT_VERIFIED;
- C3 — Nazari 2025 = ELIGIBLE;
- C4 — inventário definitivo de Reviews = PASS;
- corpus analítico v1 = Hwang 2025 + Gao 2026 + Nazari 2025;
- Zhong 2026 / older-adult review / Leite 2025 / Zettor 2025 classificados fora do núcleo analítico por scope/outcome;
- nenhum OVR-01 real criado;
- próxima etapa: resolver C2 e iniciar C5–C6 preparatórios sem persistir membership.


## 2026-10-06 — CP62

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP62.md`;
- fechamento C1–C4 consolidado;
- C1 PASS / C2 BLOCKED-NOT_VERIFIED / C3 PASS / C4 PASS;
- nenhum OVR-01 real criado;
- retomada movida para resolução de C2 e preparação C5–C6 sem persistir membership.


## 2026-10-06 — OVR-01 C5–C6 preliminary identity/membership work

- Documento 151 criado — codebook de identidade Study/Report;
- Documento 152 criado — matriz preliminar Review × primary Study;
- unidade de overlap fixada como primary Study/trial;
- GoodNight reconhecido como uma Study com múltiplos Reports;
- Eigl/Hinterberger mantido como probable same Study até confirmação final;
- Lorenz 2018/2019 mantido como probable bibliographic alias;
- overlaps Hwang/Gao/Nazari demonstrados sem calcular CCA;
- C2 permanece BLOCKED / NOT_VERIFIED;
- C5 = IN_PROGRESS;
- C6 = IN_PROGRESS;
- nenhuma membership OVR-01 persistida.


## 2026-10-06 — CP63

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP63.md`;
- codebook Study/Report e matriz preliminar de membership consolidados;
- C2 = BLOCKED / NOT_VERIFIED;
- C5 = IN_PROGRESS;
- C6 = IN_PROGRESS;
- nenhum CCA ou membership persistido;
- retomada movida para resolução de aliases/multiple Reports e fechamento C5–C6.


## 2026-10-06 — OVR-01 identity aliases corrected

- Documento 153 criado.
- Eigl 2023 e Hinterberger 2024 tratados como Studies distintos.
- Lorenz, Glozier, Hagatun e Maurer tiveram aliases de ano resolvidos.
- GoodNight permanece uma Study com múltiplos Reports.
- Documentos 151–152 atualizados.
- C2 bloqueado; C5/C6 em progresso; CCA ainda não autorizado.


## 2026-10-06 — CP64

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP64.md`;
- identidade de Eigl/Hinterberger corrigida;
- aliases de ano prioritários resolvidos;
- C2 permanece bloqueado;
- C5/C6 continuam em progresso;
- CCA permanece não autorizado.


## 2026-10-06 — OVR-01 article-list reconciliation

- Documento 154 criado;
- Hwang = 29 artigos;
- GoodNight colapsa Christensen 2016 + Batterham 2017 + Batterham 2024 em uma Study;
- Hwang = 27 Study candidates provisórios;
- Nazari = 49 linhas de artigo;
- clusters confirmados em Nazari: GoodNight, REST, DIALS, SPREAD e Ritterband/Shaffer;
- Nazari = máximo provisório de 44 Study candidates após esses clusters;
- pelo menos 17 overlaps Hwang × Nazari confirmados;
- Chan 2023 (Hwang) e Chan 2024 (Nazari) confirmados como Studies distintas;
- C2 bloqueado; C5/C6 em progresso; CCA não autorizado.


## 2026-10-06 — CP65

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP65.md`;
- listas Hwang/Nazari completas em nível de artigo consolidadas;
- cinco multiple-report clusters confirmados em Nazari;
- pelo menos 17 overlaps Hwang × Nazari confirmados;
- C2 bloqueado; C5/C6 em progresso; CCA não autorizado;
- retomada movida para fechamento Study-level de Hwang/Nazari e cruzamento Gao.


## 2026-10-06 — OVR-01 C5–C6 closed

- Documento 155 criado;
- Hwang = 27 Study candidates;
- Gao = 15 Study candidates;
- Nazari = 44 Study candidates;
- união combinada = 59 Study candidates;
- occurrences = 86;
- C5 = PASS_WITH_DOCUMENTED_UNCERTAINTY;
- C6 = PASS;
- identidade permanece AI-assisted/unverified;
- CCA não calculado;
- C2 Gao last-search date permanece bloqueado;
- próxima etapa: C7 membership completeness + C8/CCA readiness.


## 2026-10-06 — CP66

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP66.md`;
- C5 = PASS_WITH_DOCUMENTED_UNCERTAINTY;
- C6 = PASS;
- matriz preparatória = 59 Study candidates / 86 occurrences;
- CCA não calculado;
- retomada movida para C7 membership completeness e C8/CCA readiness.


## 2026-10-06 — OVR-01 C7–C8 closed

- Documento 156 criado;
- C7 = PASS;
- membership completeness estrutural = complete para Hwang, Gao e Nazari;
- complete permanece separado de identity confidence/verification;
- C8 = READY_WITH_DOCUMENTED_CONDITIONS;
- CCA não calculado;
- C2 permanece bloqueado;
- próxima etapa: C9–C12 + tentativa de resolução de C2.


## 2026-10-06 — CP67

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP67.md`;
- C7 = PASS;
- C8 = READY_WITH_DOCUMENTED_CONDITIONS;
- CCA permanece não calculado;
- retomada movida para C9–C12 + tentativa legítima de resolver C2.


## 2026-10-06 — OVR-01 C9–C12 closed

- Documento 157 criado — C9, C11 e C12;
- Documento 158 criado — C10 ROBIS;
- C9 = PASS;
- C10 = PASS_WITH_DOCUMENTED_LIMITATIONS;
- C11 = PASS_WITH_PREPARED_NAZARI_MATERIALIZATION;
- C12 = PASS_WITH_DOCUMENTED_LIMITATION;
- Hwang ROBIS = unclear;
- Gao ROBIS = unclear;
- Nazari ROBIS = high;
- certainty review-level não é inventada;
- GRADE da Evidence Sheet N2 não será reutilizado;
- C2 Gao last-search date permanece BLOCKED / NOT_VERIFIED;
- próxima etapa: gate pré-persistência consolidado.


## 2026-10-06 — CP68

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP68.md`;
- C9 = PASS;
- C10 = PASS_WITH_DOCUMENTED_LIMITATIONS;
- C11 = PASS_WITH_PREPARED_NAZARI_MATERIALIZATION;
- C12 = PASS_WITH_DOCUMENTED_LIMITATION;
- C2 permanece o único blocker explícito das condições C1–C12;
- retomada movida para gate pré-persistência consolidado, sem bypass.


## 2026-10-06 — OVR-01 consolidated pre-persistence gate

- Documento 159 criado;
- gate = **READY_WITH_AMENDMENT_REQUIRED**;
- C2 Gao last-search date permanece BLOCKED / NOT_VERIFIED;
- migration 019 permite currentness unclear, mas mantém MISSING_LAST_SEARCH_DATE como publication error;
- nenhum bypass foi autorizado;
- próxima etapa obrigatória: Emenda 01 ao protocolo developmental.


## 2026-10-06 — CP69

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP69.md`;
- gate consolidado registrado;
- nenhuma entidade real OVR-01 criada;
- retomada movida para Emenda 01 + micro-gate de autorização de persistência.


## 2026-10-06 — OVR-01 Amendment 01

- Documento 160 criado;
- Emenda 01 aplicada prospectivamente ao Documento 149;
- C2 Gao last-search date permanece **BLOCKED / NOT_VERIFIED**;
- para a rota developmental A0/A1, `last_search_date=NULL` passa a ser permitido com `currentness_status='unclear'` e rationale explícita;
- nenhuma data é inferida;
- `MISSING_LAST_SEARCH_DATE` permanece **error** do publication gate;
- publicação continua proibida;
- rota formal permanece **NOT_READY**;
- nenhuma entidade real OVR-01 criada nesta etapa.


## 2026-10-06 — OVR-01 persistence micro-gate

- Documento 161 criado;
- migration 019 conferida diretamente: last_search_date nullable, currentness `unclear` suportada e rationale exigida;
- publication blocker preservado;
- C1–C12 reavaliados sem reclassificar C2;
- micro-gate = **READY_TO_PERSIST_DEVELOPMENTAL_A0**;
- autorização limitada à persistência interna A0;
- próxima etapa: persistência real controlada + testes/rebuild/render + verificação metodológica adversarial antes de eventual A1.


## 2026-10-06 — CP70

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP70.md`;
- Emenda 01 e micro-gate consolidados;
- nenhuma entidade real OVR-01 existe ainda;
- retomada movida para a persistência controlada do OVR-01 em A0 e validação pós-persistência.

## 2026-10-06 — OVR-01 real developmental A0 persisted and validated

- criado `database/f3-real-case-ovr01-dcbti.sql`;
- criado `database/f3-real-case-ovr01-tests.sql`;
- Question/Investigation/Product próprios materializados para o OVR-01;
- Nazari materializada de forma rastreável;
- ReviewItems Hwang/Gao/Nazari persistidos;
- memberships = 27 / 15 / 44;
- occurrences = 86;
- unique primary Study candidates = 59;
- pairwise overlap derivado pelo banco = 6 / 17 / 9;
- CCA permanece exclusivamente derivado pelo banco; nenhum valor foi calculado manualmente;
- Gao mantém `last_search_date=NULL` e `currentness_status='unclear'`, sem inferência;
- comparadores permanecem separados;
- nenhuma nova meta-analysis foi criada;
- certainty review-level não foi inventada nem reutilizada do N2;
- ROBIS e memberships permanecem AI-assisted/unverified;
- nenhuma verificação humana, owner approval ou expert review foi fabricada;
- assurance permanece A0;
- publication blockers permanecem abertos;
- OVR01-T01–T14 = PASS;
- render real A0 via `OverviewOfReviewsView` = PASS;
- regressões/idempotência = PASS;
- rebuild-from-zero = PASS;
- run final 37542350632 = success;
- artifact 11449631263;
- digest `sha256:138fb9fe28432124dc6e70031bd0a99c1c11a40647ba8ff73687f3fd3cecdb93`;
- próxima etapa: verificação metodológica adversarial pós-persistência antes de eventual A1.


## 2026-10-06 — CP71

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP71.md`;
- OVR-01 = **PERSISTED_DEVELOPMENTAL_A0_VALIDATED**;
- ponteiro de continuidade movido para CP71;
- retomada movida para verificação metodológica adversarial pós-persistência;
- nenhuma promoção A1/A2/A3 ou publicação foi realizada neste checkpoint.


## 2026-10-06 — OVR-01 adversarial closure and internal A1

- Documento 162 registrou primeira verificação metodológica adversarial = **REVISE**;
- achados materiais: Search execution não sustentada, regra retrospectiva `minimum_bibliographic_sources=2` e drift da Question;
- correções aplicadas sem inferir last-search date de Gao, sem CCA manual, sem nova meta-analysis e sem controles humanos fabricados;
- OVR01-T15–T16 adicionados como guards de regressão;
- Documento 163 registrou segunda passagem adversarial = **PASS**;
- `database/f3-real-case-ovr01-assurance-a1.sql` criado;
- `database/f3-real-case-ovr01-a1-tests.sql` criado;
- assurance final = **A1 interno** por `ai_methodological_verification=passed`;
- OVR01-A1-T01–T09 = PASS;
- OVR01-RENDER-A1 = PASS;
- publication blockers formais preservados;
- owner approval, expert review e human verification continuam ausentes;
- Documento 164 criado para encerramento controlado;
- run final **37549135468** (#117) = success;
- HEAD validado `ecc04933dd5ba116345dc4dcf8d352a646b6aed7`;
- artifact **11452420926**;
- digest `sha256:4dff568129b92a6a4565c33c015afbbe7bec2cc872333b4f99b2701b9c9151a6`;
- OVR-01 = **DEVELOPMENTAL_A1_INTERNAL_VALIDATED / não publicável**;
- próxima etapa: Especificação Científica e Funcional do Monitor de Evidências.


## 2026-10-06 — CP72

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP72.md`;
- OVR-01 consolidado como **DEVELOPMENTAL_A1_INTERNAL_VALIDATED**;
- Documento 164 registrado como encerramento controlado;
- run final 37549135468 = success;
- OVR01-A1-T01–T09 e OVR01-RENDER-A1 = PASS;
- publication blockers formais preservados;
- ponteiro de continuidade movido para CP72;
- retomada movida para **Especificação Científica e Funcional do Monitor de Evidências**.


## 2026-10-06 — Evidence Monitor scientific/functional specification

- Documento 165 criado;
- Monitor definido como produto/processo de manutenção M2/M3, não N5;
- alvo científico rastreável tornou-se requisito;
- Monitoring Cycle separado de ProductVersion científica;
- ausência de mudança não gera automaticamente nova versão do alvo;
- `product.currency_state` deverá ser reutilizado para currentness;
- atualização científica material continuará ocorrendo por versionamento do produto monitorado;
- Monitor e Alerta de Evidência permanecem distintos;
- assurance do alvo não é herdado como validação automática do Monitor;
- thresholds temporais/quantitativos gerais permaneceram reservados à Fase 4;
- nenhuma migration autorizada antes da revisão de coerência arquitetural;
- próxima etapa: revisão científica/arquitetural do Monitor.


## 2026-10-06 — CP73

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP73.md`;
- Documento 165 consolidado;
- Monitor de Evidências = produto/processo M2/M3, não N5;
- nenhuma migration autorizada antes da revisão arquitetural;
- ponteiro de continuidade movido para CP73;
- retomada movida para revisão de coerência científica e arquitetural do Monitor.


## 2026-10-06 — Evidence Monitor architectural coherence

- Documento 166 criado;
- revisão arquitetural = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- Monitor será Product próprio com Investigation própria de manutenção;
- depth N será herdado do alvo; maintenance = M2/M3;
- Search do Monitor permanecerá separada da Investigation científica histórica;
- camada especializada `maintenance` foi autorizada conceitualmente;
- Search/SearchHit, currency_state, version_change_class e provenance serão reutilizados;
- Monitoring Cycle não será ProductVersion;
- candidate assessment e validity events serão especializados;
- Alert completo permanece fora desta etapa;
- data-contract readiness = READY;
- migration readiness = NOT_YET;
- próxima etapa: Contrato de Dados v0.1.


## 2026-10-06 — CP74

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP74.md`;
- Documento 166 consolidado;
- revisão arquitetural do Monitor = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- data-contract readiness = READY;
- migration readiness = NOT_YET;
- ponteiro de continuidade movido para CP74;
- retomada movida para **Contrato de Dados v0.1 do Monitor de Evidências**.


## 2026-10-06 — Evidence Monitor data contract v0.1

- Documento 167 criado;
- contrato = **DATA_CONTRACT_V0_1_READY_FOR_IMPLEMENTATION**;
- schema `maintenance` definido conceitualmente;
- oito estruturas especializadas definidas;
- cutoff do Monitor definido como baseline estático da versão monitorada;
- cycles passam a carregar cutoffs posteriores;
- Search/SearchHit, currentness, version_change_class e provenance são reutilizados;
- Monitor M2 formal v0.1 exige A2;
- M3 formal permanece bloqueado até Protocolo de Atualização da Fase 4;
- migration candidata = `database/021_evidence_monitor_contract.sql`;
- próxima etapa: migration 021 + fixture + testes + rebuild/regressões.


## 2026-10-06 — CP75

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP75.md`;
- Documento 167 consolidado;
- contrato de dados do Monitor = **READY_FOR_IMPLEMENTATION**;
- migration 021 autorizada;
- ponteiro de continuidade movido para CP75;
- retomada movida para migration 021 + fixture/testes/rebuild.


## 2026-10-06 — Evidence Monitor technical validation PASS

- Documento 168 criado;
- migration 021 implementada e endurecida;
- lifecycle corrigido para impedir Search/Event/Candidate retrospectivos em cycle terminal;
- fixture M2 formal/A2 e fixture M3 bloqueada pela fronteira da Fase 4 validadas;
- MON-T01–T12 = PASS;
- MON-T13–T32 = PASS;
- MON-T33 idempotent re-apply = PASS;
- run intermediário #120 falhou apenas por uso de `min(uuid)`, corrigido sem mudança semântica;
- run #121 = success;
- resumo textual do rebuild foi alinhado de migration 020 para 021;
- run final **37553271462** (#122) = **success**;
- HEAD validado `d7ca356c8cc4d58552a9e52868fce92f27eaad9e`;
- rebuild-from-zero through migration 021 = PASS;
- artifact **11453871816**;
- digest `sha256:71dd0b68c92ce3d30832862545ac45efbfb94cba51580d77f2673f12a94fbaf8`;
- próximo gate: **Projection Readiness da EvidenceMonitorView**.


## 2026-10-06 — CP76

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP76.md`;
- contrato técnico do Monitor v0.1 consolidado em PASS;
- migration 021 + MON-T01–T33 + rebuild = PASS;
- run final 37553271462 (#122) = success;
- ponteiro de continuidade movido para CP76;
- retomada movida para **Projection Readiness Gate da EvidenceMonitorView**.


## 2026-10-06 — Evidence Monitor Projection Readiness NOT_READY

- Documento 169 criado;
- Projection Readiness da EvidenceMonitorView = **NOT_READY**;
- PR-MON-01: múltiplas categorias de impacto não estão normalizadas;
- PR-MON-02: source policy é apenas parcialmente interpretada pelo engine;
- PR-MON-03: exceções de cobertura via MethodDecision não entram no cálculo de coverage;
- PR-MON-04: temporal consistency de cycle/Search e drift dinâmico ainda são incompletos;
- PR-MON-05: Cycle → CurrencyState ainda pode ser regravado;
- migration 022 passa a ser reservada ao **Projection Readiness hardening**;
- EvidenceMonitorView passa a ser candidata para migration 023;
- nenhum template ou Caso Real do Monitor está autorizado antes do novo gate.


## 2026-10-06 — CP77

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP77.md`;
- Documento 169 consolidado;
- EvidenceMonitorView Projection Readiness = **NOT_READY**;
- migration 022 reservada ao hardening;
- EvidenceMonitorView movida para migration candidata 023;
- ponteiro de continuidade movido para CP77;
- retomada: especificação + implementação do Projection Readiness hardening.


## 2026-10-06 — Evidence Monitor projection hardening specification

- Documento 170 criado;
- hardening spec = **READY**;
- duas estruturas auxiliares normalizadas autorizadas: `candidate_impact` e `monitor_source_requirement`;
- source exceptions reutilizarão MethodDecision;
- temporal/search drift será revalidado dinamicamente;
- CycleCurrencyState será imutável;
- publication gate será endurecido sem remover blockers da migration 021;
- migration 022 autorizada somente para hardening;
- EvidenceMonitorView permanece migration candidata 023.


## 2026-10-06 — CP78

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP78.md`;
- Documento 170 consolidado;
- migration 022 autorizada para hardening de Projection Readiness;
- EvidenceMonitorView continua adiada para migration 023;
- ponteiro de continuidade movido para CP78;
- retomada: migration 022 + fixture + MONH-T01–T24 + rebuild.


## 2026-10-06 — Evidence Monitor projection hardening technical PASS

- Documento 171 criado;
- migration 022 = PASS;
- candidate impacts múltiplos normalizados;
- source requirements normalizados;
- source/temporal exceptions integradas via MethodDecision;
- Search temporal/investigation/status drift revalidado dinamicamente;
- CycleCurrencyState tornou-se imutável;
- MON-T01–T32 = PASS;
- MONH-T01–T22 = PASS;
- MON-T33 chain 021→022 = PASS;
- MONH-T23 = PASS;
- MONH-T24 rebuild-through-022 = PASS;
- run 37555588465 (#125) = success;
- artifact 11453649661;
- próximo passo: novo Projection Readiness Gate explícito.


## 2026-10-06 — CP79

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP79.md`;
- migration 022/hardening técnico consolidado em PASS;
- MON-T01–T32 + MONH-T01–T24 = PASS;
- run 37555588465 (#125) = success;
- ponteiro de continuidade movido para CP79;
- retomada: novo Projection Readiness Gate explícito.


## 2026-10-06 — Evidence Monitor Projection Readiness READY

- Documento 172 criado;
- novo gate adversarial concluiu PR-MON-01–05 = RESOLVED;
- resíduo pós-CP79 identificado: temporal exception helper não exigia stage=search;
- migration 022 corrigida para exigir stage=search;
- MONH-T12 ampliado para rejeitar accepted exception no estágio errado;
- run final pós-correção **37555981343** (#127) = success;
- artifact **11454409428**;
- Projection Readiness = **READY**;
- migration 023 autorizada para EvidenceMonitorView 0.1;
- template/Caso Real/Alert/Fase 4 permanecem não autorizados.


## 2026-10-06 — CP80

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP80.md`;
- Projection Readiness Gate 02 = **READY**;
- migration 023 autorizada para EvidenceMonitorView 0.1;
- ponteiro de continuidade movido para CP80;
- retomada: implementação da View + testes + idempotência + rebuild.


## 2026-10-06 — EvidenceMonitorView 0.1 PASS

- Documento 173 criado;
- migration 023 implementou `oes.evidence_monitor_view/0.1`;
- target projection e cycle projection especializadas foram adicionadas;
- View é read-only/STABLE;
- quatro dimensões de estado permanecem separadas;
- target ProductVersion/InvestigationVersion permanece polimórfico e explícito;
- múltiplos CandidateImpacts são projetados sem colapso;
- source requirement fulfillment e exceptions permanecem distintos;
- histórico Cycle→CurrencyState é preservado;
- M3 Phase-4 blocker permanece visível;
- MONV-T01–T17 = PASS;
- MONV-T18 = PASS;
- MONV-T19/rebuild-through-023 = PASS;
- run final **37556593132** (#128) = success;
- HEAD validado `613a9ced4ad43a3eb890a2b5db35acf51a08127e`;
- artifact **11454488440**;
- digest `sha256:6043e52ac33800ec5d944b1a4633bfe5049a9c8ecff2613eb577aadea2916630`;
- próxima etapa: contrato de renderização + Template Operacional do Monitor;
- Caso Real, Alert e Fase 4 continuam não autorizados.


## 2026-10-06 — CP81

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP81.md`;
- EvidenceMonitorView 0.1 consolidada em PASS;
- migration 023 + MONV-T01–T19 = PASS;
- run 37556593132 (#128) = success;
- ponteiro de continuidade movido para CP81;
- retomada: contrato de renderização + Especificação do Template Operacional do Monitor.


## 2026-10-06 — Evidence Monitor presentation PASS

- Documento 174 definiu o contrato de renderização;
- Documento 175 especificou o Template Operacional;
- template, presentation map, renderer e validator implementados;
- run #129 falhou por acesso a target currency não aplicável no M3; corrigido sem mudança científica;
- run **37558043092** (#130) = success;
- artifact **11455658237**;
- Monitor formalizado na Fase 3;
- Caso Real do Monitor não é obrigatório para o fechamento taxonômico desta fase;
- próxima etapa: **Alerta de Evidência**;
- Fase 4 permanece não iniciada.


## 2026-10-06 — CP82

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP82.md`;
- Monitor de Evidências formalizado na Fase 3;
- ponteiro de continuidade movido para CP82;
- retomada: **Alerta de Evidência**, último produto da taxonomia;
- Fase 4 explicitamente não autorizada.


## 2026-10-06 — Evidence Alert scientific/architectural specification

- Documento 177 definiu o contrato científico/funcional do Alerta;
- Documento 178 fechou arquitetura em PASS_WITH_ARCHITECTURAL_DECISIONS;
- Alert será Product/ProductVersion sem nova Investigation;
- source_context Investigation será reutilizada explicitamente;
- target, sources e affected dimensions serão normalizados em maintenance;
- classification/urgency serão qualitativas e persistidas, sem thresholds/SLA;
- publicação formal exigirá A2 + human verification do conteúdo/classificação;
- Alert não terá scientific conclusion nem Product currency próprios;
- Fase 4 não foi iniciada;
- próxima etapa: Contrato de Dados v0.1.


## 2026-10-06 — CP83

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP83.md`;
- arquitetura do Alerta consolidada;
- ponteiro de continuidade movido para CP83;
- retomada: Contrato de Dados v0.1 do Alerta;
- Fase 4 permanece explicitamente não autorizada.


## 2026-10-06 — Evidence Alert data contract v0.1

- Documento 179 criado;
- contrato físico do Alerta fechado;
- migration 024 autorizada;
- View adiada até Projection Readiness explícito;
- classification/urgency continuam qualitativas, sem thresholds/SLA;
- Fase 4 permanece não iniciada.


## 2026-10-06 — CP84

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP84.md`;
- Contrato de Dados v0.1 do Alerta consolidado;
- ponteiro movido para CP84;
- migration 024 + fixtures/testes autorizados;
- Fase 4 permanece não iniciada.


## 2026-10-06 — Evidence Alert contract PASS / projection NOT_READY

- Documento 180 registrou PASS técnico da migration 024;
- run 37559879675 (#132) = success;
- AL-T01–T30 + rebuild-through-024 = PASS;
- Documento 181 executou gate adversarial de projeção;
- Projection Readiness = NOT_READY;
- blockers: child inserts pós-publicação, source-context sealing, all-source drift e EntityVersion source lineage;
- migration 025 reservada ao hardening;
- Fase 4 permanece não iniciada.


## 2026-10-06 — CP85

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP85.md`;
- contrato do Alerta tecnicamente validado;
- Projection Readiness = NOT_READY;
- ponteiro movido para CP85;
- retomada: migration 025 de hardening;
- Fase 4 permanece não iniciada.


## 2026-10-06 — Evidence Alert Projection Readiness READY

- Documento 182 registrou PASS técnico do hardening 025;
- Documento 183 reexecutou o gate adversarial;
- PR-ALT-01–04 = RESOLVED;
- run 37560513048 (#135) = success;
- ALT-H01–H13 + rebuild-through-025 = PASS;
- Projection Readiness = READY;
- migration 026 autorizada para EvidenceAlertView 0.1;
- Fase 4 permanece não iniciada.


## 2026-10-06 — CP86

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP86.md`;
- Projection Readiness do Alerta = READY;
- ponteiro movido para CP86;
- retomada: migration 026 / EvidenceAlertView 0.1;
- Fase 4 permanece não iniciada.


## 2026-10-06 — EvidenceAlertView 0.1 PASS

- Documento 184 criado;
- migration 026 implementou `oes.evidence_alert_view/0.1`;
- EAV-T01–T15 = PASS;
- EAV-T16 = PASS;
- EAV-T17/rebuild-through-026 = PASS;
- run **37560891043** (#138) = success;
- artifact **11456283842**;
- próxima etapa: contrato de renderização + Template Operacional do Alerta;
- Fase 4 permanece não iniciada.


## 2026-10-06 — CP87

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP87.md`;
- EvidenceAlertView 0.1 consolidada em PASS;
- ponteiro de continuidade movido para CP87;
- retomada: apresentação do Alerta + fechamento da Fase 3;
- Fase 4 permanece explicitamente não autorizada.


## 2026-10-06 — Evidence Alert presentation PASS

- Documentos 185–186 definiram contrato de renderização e template do Alerta;
- template, presentation map, renderer e validator implementados;
- run #139 falhou por leitura indiscriminada de campos de subtype em `monitor_origin`; corrigido;
- run #140 falhou por asserção textual excessivamente rígida do validator; corrigido;
- run **37561515491** (#141) = success;
- artifact **11456897850**;
- digest `sha256:257b26162a577f24cede0c21befd437b1cad4dc6c5847d39ef29e2755d85e099`;
- Alerta de Evidência formalizado na Fase 3.

## 2026-10-06 — Fase 3 concluída

- Documento 188 executou o Gate de Encerramento da Fase 3;
- 9/9 produtos da taxonomia = formalizados no escopo técnico/taxonômico da fase;
- validation S5 #141 = success;
- rebuild-through-026 = PASS;
- regressões globais = PASS;
- blockers reais/developmentais permanecem preservados e não foram artificialmente removidos;
- `PHASE_3_PRODUCTS = COMPLETE`;
- `PHASE_4 = NOT_STARTED / NOT_AUTHORIZED`;
- Fase 4 somente poderá começar mediante consentimento explícito do usuário em nova conversa.


## 2026-10-06 — CP88

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP88.md`;
- Gate de Encerramento da Fase 3 = **PASS**;
- 9/9 produtos da taxonomia formalizados no escopo técnico/taxonômico;
- ponteiro de continuidade movido para CP88;
- estado consolidado: `PHASE_3_COMPLETE / PHASE_4_NOT_STARTED`;
- Fase 4 permanece não iniciada e exige consentimento explícito do usuário em nova conversa.

## 2026-10-06 — Fase 4 iniciada: Protocolo Transversal de Atualização

- Freshness Gate confirmou CP88 como estado canônico de encerramento da Fase 3;
- corrigida a divergência não material do cabeçalho de STATE.md, que ainda declarava Fase 3 em desenvolvimento;
- criado o Documento 05 — Protocolo Transversal de Atualização v0.1;
- arquitetura separa versão científica, currentness, manutenção M0–M3 e estado operacional/comunicacional;
- definidos signals científicos/currentness e signals operacionais como classes distintas;
- definidos gatilhos, avaliação de materialidade, state machine de currentness, cadence grammar, relógios de SLA, priorização, propagação, governança e fronteira de automação;
- currentness canônico permanece exclusivo de ProductVersion;
- InvestigationVersion não recebe CurrencyState artificial;
- cadence vencida/ciclo incompleto não altera currentness automaticamente;
- criado o Documento 06 — revisão adversarial;
- revisão = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- M3 permanece bloqueado por `M3_TRANSVERSAL_UPDATE_POLICY_NOT_OPERATIONAL`;
- Documento 05 não remove nem contorna o blocker técnico;
- nenhuma migration, View, template, renderer ou workflow foi alterado;
- última evidência técnica permanece S5 run **37561515491** (#141) = success;
- próximo passo: Contrato de Dados v0.1 do Protocolo Transversal de Atualização, antes de qualquer migration.

## 2026-10-06 — CP89

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-06_CP89.md`;
- ponteiro de continuidade movido para CP89;
- STATE atualizado para **Fase 4 — Protocolo de Atualização**;
- `PROJECT_STATE = PHASE_4_IN_PROGRESS`;
- `PHASE_4_UPDATE_PROTOCOL_ARCHITECTURE = PASS_WITH_ARCHITECTURAL_DECISIONS`;
- data contract = NOT_YET_SPECIFIED;
- migration de Fase 4 = NOT_AUTHORIZED;
- M3 formal operacional = BLOCKED;
- retomada exata: especificar maintenance policy/version, update signal, materiality assessment e update decision, seguido de gate de coerência física.

## 2026-10-07 — Phase 4 transversal update data contract PASS

- Documento 07 definiu o Contrato de Dados v0.1 do Protocolo Transversal de Atualização;
- o contrato foi endurecido adversarialmente para preservar maintenance × currentness × editorial × assurance;
- `MethodDecision` foi confirmado como conceito documental, não entidade física do baseline;
- Documento 08 executou gate de coerência física = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- migration `027_transversal_update_protocol_contract.sql` autorizada e implementada;
- sete estruturas aditivas criadas em `maintenance`;
- fixtures e bateria `F4-UP-T01–T63` implementadas;
- erro provisório no setup de T44 foi corrigido antes da validação canônica;
- workflow S5 atualizado para migration 027, F4 fixtures/tests, idempotência e rebuild;
- run **37570978847** = **success**;
- HEAD técnico validado `d56ea65c024d60c60ec77d1ab4fe9dc7be1c5fa9`;
- F4-UP-T01–T63 = **PASS**;
- F4-UP-IDEM = **PASS**;
- rebuild-through-027 = **PASS**;
- regressões F2-B/S4/S5/Monitor/Alert = **PASS**;
- artifact **11460960487**;
- digest `sha256:edbdc9dfd6bbe4cd5c5321d796fa5f912b6e28bea9d39346af70aac18e00875b`;
- Documento 09 registrou `PHASE_4_UPDATE_DATA_CONTRACT = TECHNICALLY_VALIDATED`;
- `MIGRATION_027 = PASS`;
- `M3_TRANSVERSAL_UPDATE_POLICY_NOT_OPERATIONAL` permanece ativo;
- thresholds, SLAs numéricos, score de prioridade, scheduler, notifications, auto-classification, auto-escalation, propagation e M3 readiness continuam fora do escopo.

## 2026-10-07 — CP90

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP90.md`;
- ponteiro de continuidade movido para CP90;
- primeiro contrato físico transversal da Fase 4 consolidado em PASS técnico;
- próximo passo: arquitetura de perfis de risco operacional/científico para parametrizar cadence, thresholds, SLAs e prioridade.

## 2026-10-07 — Correção de inventário: MethodDecision

- confirmado que `investigation.method_decision` existe fisicamente desde a migration 014;
- corrigida a afirmação anterior de que MethodDecision seria apenas conceito documental;
- `maintenance.update_decision` permanece como decisão especializada do protocolo de atualização;
- `investigation.method_decision` permanece como decisão metodológica ligada à InvestigationVersion;
- o PASS da migration 027 permanece válido porque sua implementação não dependia da ausência de MethodDecision;
- eventual linkage entre `reroute_method` e MethodDecision será definido explicitamente em bloco posterior, sem inferência retroativa.

## 2026-10-07 — Phase 4 risk profile and cadence baseline

- Documentos 16–17 definiram e revisaram adversarialmente os perfis de risco operacional/científico;
- `PHASE_4_UPDATE_RISK_PROFILE_ARCHITECTURE = PASS_WITH_ARCHITECTURAL_DECISIONS`;
- score agregado aditivo rejeitado;
- taxonomia paralela R0–R3 rejeitada;
- risco científico e capacidade operacional separados;
- recomendação de manutenção reutiliza o domínio canônico M0–M3;
- recomendação M3 não ativa M3;
- currentness permanece fora do perfil;
- Documentos 18–19 definiram e revisaram cadence e thresholds temporais;
- `PHASE_4_CADENCE_TEMPORAL_POLICY = PASS_WITH_ARCHITECTURAL_DECISIONS`;
- separados relógios de vigilância, processamento, reassessment de policy/profile e atualização científica;
- schedule compliance e coverage continuity permanecem distintos;
- M1 periódico = reassessment programado, sem Monitoring Cycle por default;
- M2 periódico = surveillance ativa pelo Monitor governante;
- `monitor_cycle.planned_at` preservado como instante nominal programado de início;
- overdue é estado operacional derivado e não CurrencyState;
- cadence vencida/gap não muda currentness sem UpdateSignal → MaterialityAssessment → UpdateDecision;
- nenhuma migration 028 criada;
- M3 formal permanece bloqueado.

## 2026-10-07 — CP91

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP91.md`;
- ponteiro movido para CP91;
- correção de inventário de `investigation.method_decision` reconciliada com migration 014;
- perfis de risco e política temporal consolidados;
- próximo passo: arquitetura transversal de SLA, sem durações universais antes do gate semântico.

## 2026-10-07 — CP92

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP92.md`;
- ponteiro de continuidade movido para CP92;
- reconciliado o estado pós-CP91 em README/STATE/CHANGELOG;
- confirmado diretamente que `investigation.method_decision` existe desde a migration 014;
- preservada a distinção entre `investigation.method_decision` e `maintenance.update_decision`;
- o PASS técnico da migration 027 permanece válido;
- perfis de risco e política de cadence/thresholds temporais permanecem em **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- template canônico de continuidade atualizado para exigir pausa após cada checkpoint formal;
- nenhuma migration 028 criada;
- nenhum bloco de SLA iniciado;
- próximo passo: arquitetura transversal de SLA, somente após instrução explícita do usuário.

## 2026-10-07 — Phase 4 SLA architecture baseline

- Documento 20 definiu a arquitetura transversal de SLA;
- Documento 21 executou revisão adversarial = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- `PHASE_4_SLA_ARCHITECTURE = PASS_WITH_ARCHITECTURAL_DECISIONS`;
- seis clocks mínimos definidos: detection→triage, triage→materiality, materiality→decision, decision→workflow start, workflow start→scientific completion, completion→review/publication;
- late normalization não reinicia SLA-1;
- evento anterior à vigência da SLA Rule preserva pre_policy_age sem breach retroativo;
- `materiality_qualified_at` e `decision_qualified_at` consideram verificação humana posterior;
- rule snapshot é congelada por SLA Instance;
- elapsed_time, business_calendar e fixed_deadline separados;
- nominal_due_at e effective_due_at separados;
- pause retroativa não apaga breach;
- backlog/capacidade baixa não são pause automáticas;
- execution_status e compliance_status permanecem eixos distintos;
- `breached_then_satisfied` preserva atraso histórico;
- Alert urgency/classification não contém duração universal;
- cycle lateness do Monitor permanece cadence, não SLA;
- triage transversal e workflow milestones permanecem gaps físicos;
- prioridade precisa preceder contrato físico conjunto de SLA;
- `MIGRATION_028 = NOT_AUTHORIZED`;
- `NUMERIC_SLA_DURATIONS = NOT_DEFINED`;
- M3 formal permanece bloqueado.

## 2026-10-07 — CP93

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP93.md`;
- ponteiro movido para CP93;
- SLA architecture consolidada;
- próximo passo: prioridade/escalation;
- regra de pausa obrigatória após checkpoints preservada.

## 2026-10-07 — Phase 4 retrospective audit and corrective hardening

- Documento 22 executou auditoria retrospectiva da Fase 4 até CP93;
- a arquitetura conceitual 05–21 permaneceu coerente;
- identificado que T01–T63 não espelhava um-a-um os 63 requisitos mínimos do Documento 07;
- identificados gaps de lifecycle e dynamic issue helpers;
- Documento 23 autorizou migration 028 somente como hardening corretivo;
- migration 027 permaneceu historicamente intacta;
- migration 028 passou a:
  - restringir `signal_type='other'` a combinações semânticas coerentes;
  - exigir UpdateSignal ativo para nova UpdateDecision;
  - exigir UpdateDecision ativa para novo CurrencyState linkage;
  - ampliar issue helpers de policy/signal/materiality/decision;
- criada suíte `f4-update-protocol-plan-tests.sql`;
- P01–P58 espelham Documento 07 §34 itens 1–58;
- P59–P63 são evidências explícitas de idempotência, rebuild e regressões no workflow;
- run **37576345925** (#143) falhou em P62 por erro de desenho de teste ao reexecutar baseline F2-B sobre banco enriquecido; não é evidência de PASS;
- P62/P63 foram corrigidos para certificar as regressões canônicas já executadas após migration 028;
- run **37576434417** (#144) = **success**;
- technical HEAD `3f36b5dd4103e15834adde107fedeeb1c81fb084`;
- artifact **11462802190**;
- digest `sha256:82ada290239676067daf13ec1412c0b10c1612c4a402b53f66d45ede9e097c92`;
- T01–T63 = PASS;
- P01–P63 = PASS;
- migration 027 idempotency = PASS;
- migration 028 idempotency = PASS;
- rebuild-through-028 = PASS;
- F2-B/S4/S5 = PASS;
- Monitor/Alert = PASS;
- M3 blocker preservado;
- Documento 24 fechou o bloco corretivo em **CLOSED_PASS**;
- metadados de dependência/validação dos Documentos 16/18/20 foram normalizados;
- STATE passou a explicitar que trechos antigos são snapshots históricos;
- database README atualizado para o estado pós-auditoria;
- próximo bloco permitido: prioridade/escalation.

## 2026-10-07 — CP94

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP94.md`;
- ponteiro de continuidade movido para CP94;
- auditoria retrospectiva da Fase 4 encerrada em **CLOSED_PASS**;
- contrato físico passa a `TECHNICALLY_VALIDATED_AFTER_AUDIT_HARDENING`;
- migration 028 corretiva = PASS;
- F4-UP-T01–T63 = PASS;
- F4-UP-P01–P63 = PASS;
- rebuild-through-028 = PASS;
- regressões F2-B/S4/S5 e Monitor/Alert = PASS;
- run **37576434417** (#144) = success;
- artifact **11462802190**;
- M3 formal permanece bloqueado;
- prioridade/escalation não iniciada;
- próximo passo: arquitetura transversal de prioridade e escalation;
- regra de pausa obrigatória após checkpoint preservada.

## 2026-10-07 — Phase 4 priority and escalation architecture

- Documento 25 definiu arquitetura transversal de prioridade e escalation;
- Documento 26 executou revisão adversarial;
- primeira passagem do gate = **REVISE**;
- corrigida mistura entre priority e governance: `immediate_governance` → `immediate`;
- removidos floors universais de `material_change_confirmed` isolado e `update_recommended` isolado;
- preservados dominance/composite floors de safety/validity/suspend/high criticality;
- PriorityAssessment futura distingue `proposal | authoritative`;
- materiality AI-only não sustenta floor científico autoritativo;
- target supersession/invalidation movido de dominance para lifecycle/reassessment;
- queue aggregation definida como derivada, sem apagar causalidade por signal/case;
- escalation candidate pode ser automática, mas active exige autoridade humana na baseline;
- Alert classification/reassessment_priority permanece input local, sem mapping automático;
- breach permanece operational pressure modifier;
- capacity não compensa risco/prioridade;
- dependency reach aumenta coordination pressure, não materiality;
- gate reexecutado = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- `PHASE_4_PRIORITY_ESCALATION_ARCHITECTURE = PASS_WITH_ARCHITECTURAL_DECISIONS`;
- `MIGRATION_029 = NOT_AUTHORIZED`;
- priority score/pesos numéricos não definidos;
- auto-escalation não autorizada;
- M3 formal permanece bloqueado;
- próximo passo: contrato de dados integrado do plano operacional da Fase 4, ainda sem migration.

## 2026-10-07 — CP95

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP95.md`;
- ponteiro de continuidade movido para CP95;
- arquitetura transversal de prioridade/escalation consolidada em **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- primeira revisão adversarial produziu REVISE e foi efetivamente corrigida antes do PASS;
- response_class = standard | expedited | urgent | immediate;
- priority/escalation separados;
- floors isolados não dominantes removidos;
- authority_status proposal/authoritative incorporado ao desenho;
- materiality AI-only não sustenta floor científico autoritativo;
- Alert sem mapping automático;
- breach sem circularidade com SLA;
- capacity sem compensação de risco;
- queue aggregation apenas derivada;
- auto-escalation não autorizada;
- migration 029 não autorizada;
- score/pesos numéricos não definidos;
- M3 formal permanece bloqueado;
- próximo passo: contrato de dados integrado de triage + priority/escalation + SLA + workflow milestones, ainda sem migration;
- regra de pausa após checkpoint preservada.

## 2026-10-07 — Phase 4 integrated operational control contract

- Documento 27 definiu contrato lógico integrado de triage + priority/escalation + SLA + workflow;
- Documento 28 executou gate físico adversarial;
- primeira passagem = **REVISE**;
- corrigidos 22 blockers de determinismo/lifecycle/circularidade e um achado adicional de WorkflowRound status;
- UpdatePolicy preservada como âncora, sem OperationalPlan duplicado;
- triage invalid_signal usa consistency guard deferred;
- PriorityBasis recebeu source_type/locator XOR/snapshot;
- escalation authority redundante removida e transitions fechadas;
- SLA Rule recebeu rule_code + selection_precedence;
- matrizes clock→endpoint e time_basis fechadas;
- calendar/fixed-deadline payloads fechados;
- effective due/current compliance definidos como derivados;
- SLA obligation cardinality/rebase fechados;
- WorkflowRound planned ancora SLA-4;
- WorkflowMilestone recebeu adapter_type, locator XOR, authority e precisão temporal;
- adapter matrix preserva ReviewRecord/AssuranceRecord/MethodDecision/publication gates existentes;
- risk profile físico segue dívida futura, com snapshot bridge versionado;
- recheck final = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- `INTEGRATED_OPERATIONAL_CONTROL_DATA_CONTRACT = PASS_WITH_ARCHITECTURAL_DECISIONS`;
- `READY_FOR_MIGRATION_029`;
- migration 029 autorizada somente como infrastructure contract;
- nenhuma duração SLA, score/peso, auto-escalation ou M3 unblock autorizados;
- implementação deverá cobrir F4-OC-T01–T72 + idempotência + rebuild + regressões.

## 2026-10-07 — CP96

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP96.md`;
- ponteiro de continuidade movido para CP96;
- contrato operacional integrado consolidado em **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- migration 029 autorizada somente em escopo **OPERATIONAL_CONTROL_INFRASTRUCTURE_ONLY**;
- migration 029 ainda não implementada;
- F4-OC-T01–T72 definido como plano mínimo de testes;
- nenhuma duração SLA, score/peso ou auto-escalation autorizados;
- M3 formal permanece bloqueado;
- último PASS técnico continua run **37576434417** (#144), through migration 028;
- próximo passo: implementação migration 029 + testes + validação canônica;
- modo médio seguro para implementação mecânica, com escalada para alto diante de nova decisão arquitetural;
- regra de pausa após checkpoint preservada.

## 2026-10-07 — Phase 4 operational control technical PASS

- migration 029 implementada no escopo autorizado dos Documentos 27–28;
- criadas fixtures sintéticas não normativas;
- criada suíte `database/f4-operational-control-tests.sql`;
- F4-OC-T01–T69 = PASS;
- T70 migration 029 idempotency = PASS;
- T71 rebuild-through-029 = PASS;
- T72 regressões completas = PASS;
- run canônico **37580906483** (#150) = success;
- technical HEAD `ae45918bb8cbf1ab929aec2e1af53f7239f75323`;
- artifact **11464672034**;
- digest `sha256:ec4546afc64fb5eb86b69d966905fc583cfbe43e4586abc922b57eb48e67a43c`;
- F4-UP-T01–T63 e P01–P63 permanecem verdes;
- migrations 021–029 aplicáveis permanecem idempotentes conforme workflow;
- M3 blocker preservado;
- runs #145–#149 classificadas como diagnósticas/falhas não canônicas, detalhadas no Documento 29;
- Documento 29 registra `INTEGRATED_OPERATIONAL_CONTROL_DATA_CONTRACT = TECHNICALLY_VALIDATED`;
- nenhum número SLA normativo, priority score, auto-escalation ou M3 unblock foi introduzido.

## 2026-10-07 — CP97

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP97.md`;
- ponteiro de continuidade movido para CP97;
- migration 029 e contrato operacional integrado = **TECHNICALLY_VALIDATED**;
- F4-OC-T01–T72 = PASS;
- run canônico **37580906483** (#150) = success;
- artifact **11464672034**;
- rebuild-through-029 = PASS;
- regressões completas = PASS;
- M3 blocker preservado;
- documentos agregados reconciliados após período de baixa visibilidade na interface;
- próximo bloco da Fase 4 ainda não selecionado;
- Fase 5 não iniciada;
- regra de pausa após checkpoint preservada.


## 2026-10-07 — Phase 4 UpdateRiskProfile physical contract

- selecionada a normalização física do UpdateRiskProfile como próxima dívida estrutural após CP97;
- Documento 30 definiu contrato físico candidato;
- Documento 31 executou gate adversarial;
- primeira passagem = **REVISE**;
- provenance dimensional foi normalizada em estrutura própria;
- authority do profile composto foi separada da authority operacional de B5;
- triggers receberam source_type/locator XOR;
- policy basis ganhou lifecycle/supersession;
- snapshots históricos foram grandfathered sem backfill fabricado;
- novos PriorityAssessment deverão usar profile físico + serializer canônico após migration 030;
- proposal incompleto não pode alimentar PriorityAssessment;
- recheck final = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- `READY_FOR_MIGRATION_030`;
- migration 030 ainda não implementada;
- F4-RP-T01–T87 definido como plano mínimo;
- M3 blocker preservado.

## 2026-10-07 — CP98

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP98.md`;
- ponteiro de continuidade movido para CP98;
- contrato físico UpdateRiskProfile = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- migration 030 = **AUTHORIZED_IN_STRICT_SCOPE**, ainda não implementada;
- F4-RP-T01–T87 definido como plano mínimo;
- provenance dimensional, authority, carry-forward e snapshot adoption fechados;
- sem backfill fabricado de profiles/policy links históricos;
- sem risk score, numeric cadence, numeric SLA ou auto policy change;
- M3 blocker preservado;
- último PASS técnico continua run **37580906483** (#150);
- próximo passo: implementação migration 030 + S5/idempotência/rebuild/regressões;
- regra de pausa após checkpoint preservada.

## 2026-10-07 — Phase 4 UpdateRiskProfile technical PASS

- migration 030 implementada no escopo dos Documentos 30–31;
- criadas fixtures sintéticas `f4-risk-profile-fixtures.sql`;
- criada suíte `f4-risk-profile-tests.sql`;
- F4-RP-T01–T84 = PASS;
- T85 migration 030 idempotency = PASS;
- T86 rebuild-through-030 = PASS;
- T87 regressões completas = PASS;
- F4-OC foi adaptado para profile físico sem relaxar seus invariantes;
- S5 run canônico **37618433929** (#161) = success;
- technical HEAD `dc9ced9f91817441d0b87063c55057cde1c3c3b7`;
- artifact **11480858194**;
- digest `sha256:2fa282d226fd78cce87a7240658bf0f1a37b18afef6d29014335b170316183d7`;
- M3 blocker preservado;
- runs #153–#160 registradas como diagnósticas/não canônicas no Documento 32;
- `UPDATE_RISK_PROFILE_PHYSICAL_CONTRACT = TECHNICALLY_VALIDATED`;
- `MIGRATION_030 = PASS`;
- nenhum risk score, numeric cadence, numeric SLA, auto-policy change ou M3 unblock foi introduzido;
- próxima dívida da Fase 4 ainda não selecionada.

## 2026-10-07 — CP99

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP99.md`;
- ponteiro de continuidade movido para CP99;
- UpdateRiskProfile físico e migration 030 = **TECHNICALLY_VALIDATED**;
- F4-RP-T01–T87 = PASS;
- run canônico **37618433929** (#161) = success;
- artifact **11480858194**;
- rebuild-through-030 = PASS;
- regressões completas = PASS;
- M3 blocker preservado;
- runs #153–#160 classificadas como diagnósticas/não canônicas no Documento 32;
- próxima dívida da Fase 4 ainda não selecionada;
- Fase 5 não iniciada;
- regra de pausa após checkpoint preservada.

## 2026-10-07 — Phase 4 propagation/re-baselining architecture

- selecionada propagation/re-baselining como próxima dívida estrutural após CP99;
- criado o Documento 33 — Arquitetura Transversal de Propagação de Mudanças e Re-baselining;
- separado fan-out de impacto de re-baselining same-entity;
- preservada semântica same-target de supersedes_update_policy_uuid;
- proibido retarget in-place de MonitorTarget;
- definido que novo target M2/M3 requer novo Monitor ProductVersion/binding explícito;
- preservados históricos de UpdateSignal, PriorityAssessment, Escalation, SLA, Workflow e Alert;
- dependency_edge permanece projeção auxiliar, não registro authoritative de decisão;
- nenhuma migration autorizada;
- scheduler, notifications, auto-escalation, numeric SLA e M3 unblock permanecem fora do escopo;
- próximo passo: revisão adversarial do Documento 33.

## 2026-10-07 — Propagation/re-baselining adversarial gate

- criado o Documento 34 — Revisão Adversarial da Arquitetura de Propagação e Re-baselining;
- primeira passagem = **REVISE**;
- Documento 33 foi hardenizado em AR-F4-PR01–PR20;
- maintainable/intermediate targets, missing-policy handling e propagation source adapter foram fechados;
- cardinalidade candidate/path, cycle/depth guard e lineage validation foram fechados;
- old/new target chain, planned/activated rebaseline e concurrency foram fechados;
- cross-target UpdatePolicy lineage permanece separada de same-target supersession;
- new M2/M3 policy exige novo Monitor ProductVersion current e target coerente;
- coverage partitions, risk-profile readiness e SLA Rule/Instance handover foram fechados;
- workflow/priority/escalation históricos permanecem não-retargetáveis;
- authority domain foi explicitado;
- recheck final = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- `PROPAGATION_REBASELINE_PHYSICAL_CONTRACT = AUTHORIZED_FOR_SPECIFICATION_ONLY`;
- nenhuma migration foi autorizada;
- M3 blocker preservado;
- próximo passo: Contrato Físico v0.1 + novo gate.

## 2026-10-07 — CP100

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP100.md`;
- ponteiro de continuidade movido para CP100;
- arquitetura de propagation/re-baselining = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- Documento 34 registrou primeira passagem REVISE e recheck final PASS_WITH_ARCHITECTURAL_DECISIONS;
- contrato físico de propagation/re-baselining autorizado apenas para especificação;
- nenhuma migration autorizada;
- M3 blocker preservado;
- último PASS técnico permanece run **37618433929** (#161);
- próximo passo: especificar Contrato Físico v0.1 e executar novo gate;
- Fase 5 não iniciada;
- regra de pausa após checkpoint preservada.

## 2026-10-07 — Propagation/re-baselining physical contract candidate

- criado Documento 35 — Contrato Físico v0.1 de Propagation/Re-baselining;
- normalizados PropagationAssessment/Candidate/Path/PathStep;
- especificado adapter futuro PropagationCandidate → UpdateSignalSource;
- especificado RebaselineDecision e child records explícitos para policy/Monitor/profile/coverage/SLA/signal/workflow;
- definido grandfathering prospectivo sem backfill fabricado;
- definido plano mínimo F4-PRB-T01–T128;
- migration 031 permanece não autorizada;
- M3 blocker preservado;
- próximo passo: gate adversarial/físico do contrato.

## 2026-10-07 — Propagation/re-baselining physical gate

- criado Documento 36 — Gate Adversarial/Físico do contrato;
- primeira passagem física = **REVISE**;
- Documento 35 foi hardenizado para corrigir target eligibility, max_depth, no_action/path completeness, version chain normalizada, lifecycle/concorrência, policy/profile/coverage/signal/SLA grandfathering e causal basis;
- removida invalidação de UpdateSignal apenas por target supersession;
- adicionado contract epoch técnico para grandfathering prospectivo;
- adicionados guards causais para update_decision/workflow/propagation_candidate;
- test plan expandido para **F4-PRB-T01–T145**;
- recheck final = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- `MIGRATION_031 = AUTHORIZED_IN_STRICT_SCOPE`;
- M3 blocker preservado;
- próximo passo: implementação mecânica da migration 031 + fixtures/testes/S5;
- modo médio passa a ser suficiente enquanto o escopo permanecer fechado.

## 2026-10-07 — CP101

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP101.md`;
- ponteiro de continuidade movido para CP101;
- contrato físico de propagation/re-baselining = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- F4-PRB-T01–T145 = plano mínimo aprovado;
- migration 031 autorizada em escopo estrito e ainda não implementada;
- M3 blocker preservado;
- último PASS técnico permanece run **37618433929** (#161);
- próximo passo: implementação migration 031 + fixtures/testes/S5;
- modo médio suficiente para implementação mecânica;
- Fase 5 não iniciada;
- regra de pausa após checkpoint preservada.


## 2026-10-07 — Migration 031 technical PASS

- implementada migration lógica `031_propagation_rebaseline_contract.sql` com fragments 031a–031e;
- implementados PropagationAssessment/Candidate/Path/PathStep, RebaselineDecision/chain e child handover validators;
- implementado adapter estruturado PropagationCandidate → UpdateSignalSource;
- adicionadas fixtures sintéticas e suíte **F4-PRB-T01–T145**;
- migration 031 idempotency = **PASS**;
- rebuild-through-031 = **PASS**;
- regressões F4-UP/F4-OC/F4-RP/F2-B/S4/S5/F3/Monitor/Alert = **PASS**;
- S5 run canônico **37644296649** (#167) = success;
- technical HEAD `5da1d932f9509214db6a658a2ed5ca830ec7b6c1`;
- job **112870931087** = success;
- artifact **11494595216**;
- digest `sha256:1934c9068c24dc17ea505fd353901270eef3ab3a8cc48cbd74cba0de5132922a`;
- runs #163–#166 classificadas como diagnósticas/intermediárias;
- M3 blocker preservado;
- sem numeric SLA/cadence, scheduler, notifications, auto-propagation/rebaseline ou currentness automático;
- próximo passo: checkpoint técnico e seleção explícita da próxima dívida da Fase 4.

## 2026-10-07 — CP102

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP102.md`;
- ponteiro de continuidade movido para CP102;
- migration 031 / propagation-rebaselining físico = **TECHNICALLY_VALIDATED**;
- F4-PRB-T01–T145 = PASS;
- idempotência 031 = PASS;
- rebuild-through-031 = PASS;
- regressões completas = PASS;
- run canônico **37644296649** (#167) = success;
- artifact **11494595216**;
- digest `sha256:1934c9068c24dc17ea505fd353901270eef3ab3a8cc48cbd74cba0de5132922a`;
- runs #163–#166 permanecem diagnósticas/intermediárias;
- M3 blocker preservado;
- próxima dívida da Fase 4 ainda não selecionada;
- Fase 5 não iniciada;
- regra de pausa após checkpoint preservada.


## 2026-10-07 — Seleção do próximo bloco da Fase 4

- criado Documento 38 — Seleção da Próxima Dívida da Fase 4;
- selecionado **TEMPORAL_CALIBRATION** como próximo bloco;
- bloco permanece **SELECTED_NOT_STARTED**;
- cadence/thresholds normativos e durações SLA devem ser calibrados antes de scheduler/notifications/M3 readiness;
- priority score/pesos não foram promovidos a dívida obrigatória: baseline qualitativo permanece deliberado;
- nenhum número normativo foi definido;
- scheduler/notifications não iniciados;
- auto-escalation continua não autorizada;
- M3 formal continua bloqueado;
- recomendado modo alto antes de iniciar metodologia/calibração.

## 2026-10-07 — CP103

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP103.md`;
- ponteiro de continuidade movido para CP103;
- próximo bloco selecionado = **TEMPORAL_CALIBRATION**;
- bloco permanece **SELECTED_NOT_STARTED**;
- priority score/pesos não são requisito do baseline;
- nenhum número normativo foi definido;
- scheduler/notifications não iniciados;
- auto-escalation continua não autorizada;
- M3 continua bloqueado;
- modo alto recomendado antes da metodologia;
- Fase 5 não iniciada;
- regra de pausa após checkpoint preservada.


## 2026-10-07 — Gate da metodologia de calibração temporal

- Documento 39 criado e hardenizado;
- Documento 40 primeira passagem = **REVISE**;
- recheck final = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- metodologia por envelopes preservada sem score aditivo;
- necessidade científica não mapeia automaticamente para intervalos;
- seleção passa a usar constraints + Pareto/dominância;
- source latency não determina cadence isoladamente;
- replay deve incluir censura/missingness/falhas;
- Priority→SLA snapshot temporal fechado;
- provisional calibration permanece fora de rules ativas;
- repeated breach não autoriza relaxamento automático;
- external deadline exige compatibilidade semântica;
- pré-requisitos físicos de cadence/SLA foram identificados;
- autorizada somente a especificação física desses pré-requisitos;
- nenhum numeric cadence/SLA, calendário real, migration 032, scheduler, notifications ou M3 foi autorizado.

## 2026-10-07 — CP104

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP104.md`;
- ponteiro de continuidade movido para CP104;
- metodologia de calibração temporal = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- pré-requisitos físicos = **AUTHORIZED_FOR_SPECIFICATION_ONLY**;
- nenhum numeric cadence/SLA, calendário real ou migration 032 autorizado;
- scheduler/notifications/auto-escalation continuam não autorizados;
- M3 continua bloqueado;
- último PASS técnico permanece S5 #167;
- próximo passo: especificar contrato físico v0.1 dos pré-requisitos e submeter a novo gate;
- modo alto recomendado;
- Fase 5 não iniciada;
- pausa obrigatória preservada.


## 2026-10-07 — Contrato físico de calibração temporal

- criado Documento 41 — contrato físico v0.1 dos pré-requisitos;
- criado Documento 42 — primeira passagem física = **REVISE**;
- Documento 41 hardenizado;
- Documento 41A incorporado como anexo de auditabilidade;
- Documento 43 = recheck final **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- uploads manuais 41A/43 reconciliados e verificados por blob SHA;
- migration 032 autorizada apenas em escopo estrito de infraestrutura;
- plano mínimo aprovado = **F4-TCAL-PH-T01–T230**;
- nenhum valor real de cadence/SLA/grace/warning/escalation ou calendário real autorizado;
- scheduler/notifications/auto-escalation continuam não autorizados;
- M3 continua bloqueado;
- próximo passo: implementar migration 032 + fixtures/testes e validar tecnicamente.

## 2026-10-07 — CP105

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP105.md`;
- ponteiro de continuidade movido para CP105;
- contrato físico de calibração temporal = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- migration 032 autorizada somente em escopo estrito de infraestrutura;
- plano mínimo aprovado = **F4-TCAL-PH-T01–T230**;
- nenhum valor normativo real autorizado;
- scheduler/notifications/auto-escalation continuam não autorizados;
- M3 continua bloqueado;
- próximo passo: implementar migration 032 + fixtures/testes e validar tecnicamente;
- modo médio suficiente para implementação mecânica;
- Fase 5 não iniciada;
- pausa obrigatória preservada.


## 2026-10-07 — Migration 032 technical PASS

- implementada `database/032_temporal_calibration_prerequisites.sql` com fragments 032a–032d;
- adicionadas fixtures sintéticas de cadence e SLA/calendar v0.1;
- adicionada suíte dedicada **F4-TCAL-PH-T01–T230**;
- T01–T230 = **PASS**;
- migration 032 idempotent re-apply = **PASS**;
- rebuild-through-032 = **PASS**;
- regressões F4/F2-B/S4/S5/F3 = **PASS**;
- Documento 44 registra o resultado técnico canônico;
- HEAD técnico: `657c69024fafb6c2e6311d47091d5897730668fd`;
- S5 run `37690201061`, job `113028117278`, conclusion `success`;
- artifact `oes-s5-evidence-37690201061`, ID `11512707774`, 250711 bytes;
- digest `sha256:bb145efb29d7c30e607136defa09c828711162e27ac71a307df229449980f826`;
- nenhum valor temporal normativo real autorizado;
- scheduler/notifications/auto-escalation continuam não autorizados;
- M3 continua bloqueado;
- Fase 5 não iniciada;
- próximo passo: checkpoint CP106 e retorno metodológico em modo alto antes de qualquer calibração normativa.


## 2026-10-07 — CP106

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP106.md`;
- ponteiro de continuidade movido para CP106;
- migration 032 = **implemented and technically validated**;
- **F4-TCAL-PH-T01–T230 = PASS**;
- idempotência 032 = **PASS**;
- rebuild-through-032 = **PASS**;
- S5 canônico = **PASS**;
- run `37690201061`, job `113028117278`;
- artifact ID `11512707774`, digest `sha256:bb145efb29d7c30e607136defa09c828711162e27ac71a307df229449980f826`;
- valores temporais normativos continuam não autorizados;
- scheduler/notifications/auto-escalation continuam não autorizados;
- M3 continua bloqueado;
- Fase 5 não iniciada;
- próximo passo: decisão metodológica/governamental em modo alto;
- pausa obrigatória preservada.


## 2026-10-07 — Seleção do sub-bloco de Evidence Readiness

- criado `docs/governance/45-inventario-pos-cp106-selecao-evidence-readiness-calibracao-temporal.md`;
- inventário pós-CP106 confirmou que não há débito estrutural anterior com prioridade superior à trilha de calibração temporal;
- infraestrutura física v0.1 está tecnicamente validada;
- base temporal/operacional disponível no repositório permanece test-only/synthetic para fins de calibração;
- calibração normativa real não pode ser aberta genericamente como `sufficient_for_calibration`;
- próximo sub-bloco selecionado = **TEMPORAL_CALIBRATION_EVIDENCE_READINESS**;
- nenhum valor normativo autorizado;
- nenhum novo migration autorizado;
- scheduler/notifications permanecem dependentes e deferidos;
- auto-escalation não autorizado;
- M3 permanece bloqueado;
- Fase 5 não iniciada;
- próximo passo: protocolo de Evidence Readiness v0.1 + gate adversarial, em modo alto.


## 2026-10-07 — CP107

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP107.md`;
- ponteiro de continuidade movido para CP107;
- trilha temporal permanece prioritária;
- calibração normativa real = **BLOCKED_PENDING_REAL_EVIDENCE_READINESS**;
- próximo sub-bloco = **TEMPORAL_CALIBRATION_EVIDENCE_READINESS**;
- Calibration Dossier real ainda não autorizado;
- nenhum valor temporal normativo autorizado;
- nenhum novo migration autorizado;
- scheduler/notifications deferidos;
- auto-escalation não autorizada;
- M3 bloqueado;
- Fase 5 não iniciada;
- próximo passo: Protocolo de Evidence Readiness v0.1 + gate adversarial;
- pausa obrigatória preservada.


## 2026-10-07 — Evidence Readiness protocol adversarial PASS

- criado Documento 46 — Protocolo de Evidence Readiness para Calibração Temporal v0.1;
- criado Documento 47 — gate adversarial do protocolo;
- primeira passagem = **REVISE**;
- hardening aplicado ao Documento 46;
- recheck final = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- READY exige prova positiva de realidade, blocker set vazio e human verification;
- cohort/window/denominator e representatividade ficam explícitos;
- fonte externa material precisa de locator auditável;
- measurement schedule permanece non-normative e não vira policy por inércia;
- drift invalida READY até reassessment;
- first real readiness assessment = autorizado para seleção/execução sob o protocolo;
- Calibration Dossier real continua condicionado a context-specific READY;
- nenhum valor normativo autorizado;
- nenhum novo migration autorizado;
- scheduler/notifications deferidos;
- auto-escalation não autorizada;
- M3 bloqueado;
- Fase 5 não iniciada.


## 2026-10-07 — CP108

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP108.md`;
- ponteiro de continuidade movido para CP108;
- Documento 46 = protocolo de Evidence Readiness temporal v0.1;
- Documento 47 = gate adversarial; primeira passagem REVISE, recheck final PASS_WITH_ARCHITECTURAL_DECISIONS;
- first real readiness assessment = autorizado sob protocolo;
- Calibration Dossier real = condicionado a context-specific READY;
- nenhum valor temporal normativo autorizado;
- nenhum novo migration autorizado;
- scheduler/notifications deferidos;
- auto-escalation não autorizada;
- M3 bloqueado;
- Fase 5 não iniciada;
- próximo passo: seleção do primeiro exact real context para readiness assessment;
- pausa obrigatória preservada.


## 2026-10-07 — Primeiro Evidence Readiness Assessment real

- criado `docs/governance/48-primeiro-evidence-readiness-assessment-real-n1-cadence.md`;
- primeiro contexto real selecionado: ProductVersion 2 do Caso Real N1-01, cadence readiness em policy_aggregate;
- target real/publicado/A2 confirmado;
- searches e provenance reais preservados;
- fixtures F3/F4 explicitamente excluídas da evidência normativa;
- resultado = **INSUFFICIENT_EVIDENCE**;
- READY_FOR_CALIBRATION = **NO**;
- Calibration Dossier real para o contexto = **NOT_AUTHORIZED**;
- blockers: need evidence/UpdateRiskProfile real, source characterization, prospective observation, authority, feasibility e replay;
- nenhum valor temporal normativo definido;
- nenhum novo migration autorizado;
- scheduler/notifications deferidos;
- auto-escalation não autorizada;
- M3 bloqueado;
- próximo passo: decidir entre Temporal Observation Plan não normativo para N1-01 ou segundo readiness assessment real.


## 2026-10-07 — CP109

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP109.md`;
- ponteiro de continuidade movido para CP109;
- primeiro readiness assessment real concluído no N1-01 / ProductVersion 2 / cadence / policy_aggregate;
- resultado = **INSUFFICIENT_EVIDENCE**;
- READY_FOR_CALIBRATION = **NO**;
- Calibration Dossier real para o contexto = **NOT_AUTHORIZED**;
- Temporal Observation Plan ainda não especificado;
- nenhum valor temporal normativo autorizado;
- nenhum novo migration autorizado;
- scheduler/notifications deferidos;
- auto-escalation não autorizada;
- M3 bloqueado;
- Fase 5 não iniciada;
- próximo passo: decidir entre observation plan não normativo para N1-01 ou segundo readiness assessment real;
- pausa obrigatória preservada.


## 2026-10-07 — Reconciliação do readiness e seleção do segundo contexto real

- criado `docs/governance/49-reconciliacao-selecao-segundo-evidence-readiness-real.md`;
- corrigida prospectivamente, sem reescrever Documento 48, a caracterização incorreta do N2/dCBT-I;
- CP28 e Documentos 66–67 confirmam N2 como A2/published com owner governance approval;
- resultado do primeiro readiness N1-01 preservado: `INSUFFICIENT_EVIDENCE`;
- justificativa comparativa de seleção do Documento 48 = parcialmente corrigida;
- Opção B selecionada antes de Observation Plan prospectivo;
- segundo contexto = N2 Caso Real 01 / ProductVersion `81000000-0000-0000-0000-000000000701` / cadence / policy_aggregate;
- segundo assessment = **SELECTED_NOT_EXECUTED**;
- Temporal Observation Plan N1-01 = deferido até o segundo assessment;
- nenhum valor temporal normativo ou Calibration Dossier real autorizado;
- nenhum novo migration autorizado;
- scheduler/notifications deferidos; auto-escalation não autorizada; M3 bloqueado;
- Fase 5 não iniciada;
- próximo passo: checkpoint e, em modo alto, executar o segundo Evidence Readiness Assessment real.


## 2026-10-07 — CP110

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP110.md`;
- ponteiro de continuidade movido para CP110;
- divergência factual do Documento 48 reconciliada prospectivamente no Documento 49;
- N1-01 `INSUFFICIENT_EVIDENCE` preservado;
- N2/dCBT-I ProductVersion `81000000-0000-0000-0000-000000000701` selecionado como segundo contexto de cadence readiness;
- segundo assessment ainda não executado;
- Observation Plan N1-01 deferido até o segundo assessment;
- nenhum valor temporal normativo, Calibration Dossier real ou migration nova autorizado;
- scheduler/notifications deferidos; auto-escalation não autorizada; M3 bloqueado;
- Fase 5 não iniciada;
- próximo passo: segundo Evidence Readiness Assessment real em modo alto;
- pausa obrigatória preservada.


## 2026-10-07 — Segundo Evidence Readiness Assessment real

- criado `docs/governance/50-segundo-evidence-readiness-assessment-real-n2-cadence.md`;
- contexto = N2 Caso Real 01 / ProductVersion `81000000-0000-0000-0000-000000000701` / cadence / policy_aggregate;
- evidence cut-off = HEAD `98f15efddf5bb2bafa6d71a7dd35cc0a575edaf2`;
- target confirmado A2/published/current;
- 4 Search rows reais em PubMed/MEDLINE, BVS/LILACS e ClinicalTrials.gov;
- 6 SearchHits e 6 ScreeningDecisions persistidos;
- resultado = **INSUFFICIENT_EVIDENCE**;
- READY_FOR_CALIBRATION = **NO**;
- blockers = need evidence, source characterization, prospective observation, human authority, feasibility e replay;
- diversity de fontes de produção não foi tratada como substituto para surveillance longitudinal;
- comparação N1/N2 mostrou recorrência dos blockers centrais;
- terceiro readiness assessment imediato não selecionado;
- próximo problema = desenho de aquisição temporal não normativa;
- nenhum Calibration Dossier, valor temporal normativo ou migration nova autorizado;
- scheduler/notifications deferidos; auto-escalation não autorizada; M3 bloqueado;
- Fase 5 não iniciada.


## 2026-10-07 — CP111

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP111.md`;
- ponteiro movido para CP111;
- Documento 50 consolidado como segundo readiness assessment real;
- N2/dCBT-I = **INSUFFICIENT_EVIDENCE / READY_FOR_CALIBRATION=NO**;
- comparação N1/N2 confirma recorrência de blockers temporais estruturais/operacionais;
- `TWO_REAL_CONTEXTS_ASSESSED = YES`;
- `THIRD_IMMEDIATE_READINESS_ASSESSMENT = NOT_SELECTED`;
- `TEMPORAL_EVIDENCE_ACQUISITION_DESIGN = NEXT_DECISION`;
- nenhum valor temporal normativo, Calibration Dossier real ou migration nova autorizado;
- scheduler/notifications deferidos; auto-escalation não autorizada; M3 bloqueado;
- Fase 5 não iniciada;
- próximo passo: decidir em modo alto entre plano transversal reutilizável + instância piloto versus plano inicialmente específico de um target;
- pausa obrigatória preservada.


## 2026-10-07 — Arquitetura de aquisição de evidência temporal não normativa

- criado Documento 51 com arquitetura candidata `REUSABLE_TRANSVERSAL_PROTOCOL_PLUS_TARGET_INSTANCE`;
- criado Documento 52; primeira passagem adversarial = **REVISE**;
- hardening aplicado ao Documento 51 para shadow-M2, storage semantics, latency endpoints, authority, outcome model, drift, stopping, data governance e anti-anchoring;
- criado Documento 53; recheck final = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- primeira Observation Plan Instance = autorizada apenas para seleção/especificação;
- observação prospectiva real continua não autorizada;
- M1 pilot não é Monitor e não usa MonitoringCycle;
- pre-calibration measurement não usa CadenceObservation;
- semantic storage mapping obrigatório;
- authority humana explícita obrigatória antes de execução;
- Result Package deve retornar a novo Evidence Readiness antes de qualquer Calibration Dossier;
- novo physical contract fica deferido até lacuna material comprovada pela instância;
- nenhum valor normativo ou migration nova autorizado;
- scheduler/notifications deferidos; auto-escalation não autorizada; M3 bloqueado;
- Fase 5 não iniciada;
- próximo passo: checkpoint e seleção/especificação do primeiro target piloto em modo alto.


## 2026-10-07 — CP112

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP112.md`;
- ponteiro movido para CP112;
- Documentos 51–53 consolidam arquitetura de aquisição temporal não normativa;
- first pass adversarial = REVISE; recheck final = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- arquitetura escolhida = protocolo transversal reutilizável + instância target/source-specific;
- primeira instância autorizada somente para seleção/especificação;
- execução prospectiva real continua não autorizada;
- semantic storage mapping, Observation Epoch e authority humana explícita obrigatórios;
- M1 pilot não é Monitor e pre-calibration measurement não usa CadenceObservation;
- physical contract/migration nova deferidos até necessidade material comprovada;
- nenhum valor temporal normativo autorizado;
- scheduler/notifications deferidos; auto-escalation não autorizada; M3 bloqueado;
- Fase 5 não iniciada;
- próximo passo: selecionar N1-01 ou N2/dCBT-I e especificar a primeira instância piloto, em modo alto;
- pausa obrigatória preservada.


## 2026-10-07 — Primeira Temporal Observation Plan Instance

- criado Documento 54: N2/dCBT-I selecionado como primeiro target da TOPI;
- escolha baseada em information gain, source complexity, cost, storage semantics, authority, data governance e overfitting;
- TOPI-N2-DCBTI-01 especificada em Phase A e Phase B;
- Phase A = characterization/authority/data-governance/risk-profile evidence preparation;
- Phase B bloqueada até Result Package + amendment v0.2 + recheck;
- measurement schedule não selecionada para evitar anchoring antes de source characterization;
- criado Documento 55: gate target-specific = **PASS_FOR_AUTHORITY_REQUEST_ONLY**;
- Phase A specification = PASS; execution ainda bloqueada;
- criado Documento 56: pacote de decisão de authority;
- `AUTHORITY_DECISION = PENDING`;
- mensagens genéricas não valem como approval do Documento 56;
- nenhuma source interaction real autorizada;
- nenhum valor temporal normativo ou migration nova autorizado;
- Phase B, scheduler, notifications, auto-escalation e M3 permanecem bloqueados;
- Fase 5 não iniciada.


## 2026-10-07 — CP113

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP113.md`;
- ponteiro movido para CP113;
- TOPI-N2-DCBTI-01 = primeira instância temporal não normativa selecionada;
- Documento 55 = PASS_FOR_AUTHORITY_REQUEST_ONLY;
- Documento 56 = authority package pendente de decisão explícita;
- Phase A execution não autorizada; Phase B bloqueada;
- measurement schedule não selecionada;
- nenhuma source interaction real autorizada antes da decisão;
- nenhum valor temporal normativo ou migration nova autorizado;
- Fase 5 não iniciada;
- próximo passo: decisão explícita APPROVED / REVISE / REJECTED sobre Phase A / Documento 56;
- modo médio suficiente após a decisão salvo nova complexidade arquitetural/metodológica;
- pausa obrigatória preservada.


## 2026-10-07 — TOPI-N2-DCBTI-01 Phase A

- owner aprovou explicitamente Phase A / Documento 56 / TOPI-N2-DCBTI-01;
- criado Documento 57 registrando operational execution authority;
- executada somente Phase A autorizada;
- criado Documento 58 — Phase A Characterization Package;
- PubMed caracterizado com E-utilities, CRDT/EDAT e controles de acesso/uso;
- BVS/LILACS caracterizado parcialmente; portal/IAHx/FI-Admin e record dates documentados, mas acesso programático público reproduzível ainda não estabelecido;
- ClinicalTrials.gov caracterizado com API v2 REST/OpenAPI/JSON e posting-date fields;
- limitações do canal de ferramenta não foram reclassificadas como source failures;
- UpdateRiskProfile permanece evidence-preparation only;
- measurement schedule permanece NOT_SELECTED;
- Phase B continua não autorizada;
- nenhum valor temporal normativo, Calibration Dossier, UpdatePolicy, Monitor ou migration nova;
- próximo passo: Plan Amendment v0.2 + novo gate + nova authority antes de qualquer Phase B.


## 2026-10-07 — CP114

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP114.md`;
- ponteiro movido para CP114;
- Documento 57 registra owner APPROVED para Phase A;
- Documento 58 conclui Phase A com source-specific limitations;
- PubMed e ClinicalTrials.gov seguem para desenho potencial de Phase B sob controles;
- BVS/LILACS permanece parcial e bloqueado para repeated programmatic measurement até resolução do access path ou desenho manual explícito;
- UpdateRiskProfile permanece evidence-preparation only;
- measurement schedule não selecionada;
- Phase B não autorizada;
- nenhum normative temporal value ou migration nova;
- M3 bloqueado; Fase 5 não iniciada;
- próximo passo: Plan Amendment v0.2 em modo alto;
- pausa obrigatória preservada.


## 2026-10-07 — TOPI Plan Amendment v0.2 / Phase B boundary

- criado Documento 59 — Plan Amendment v0.2 candidate;
- PubMed + ClinicalTrials.gov selecionados como candidate sources da Phase B;
- BVS/LILACS mantido como `DEFERRED_SOURCE_DEBT`, sem completeness claim;
- event model definido como source-specific non-normative measurement event;
- physical gap confirmado para repeated pre-calibration measurement;
- Artifact-only storage rejeitado como event store suficiente;
- Search, EvidenceEvent e CadenceObservation rejeitados como substitutos semânticos;
- measurement schedule permanece deferido;
- criado Documento 60 — recheck = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- physical contract autorizado somente para specification;
- migration, Phase B authority e Phase B execution continuam não autorizados;
- nenhum valor temporal normativo autorizado;
- M3 bloqueado; Fase 5 não iniciada.


## 2026-10-07 — CP115

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-07_CP115.md`;
- ponteiro movido para CP115;
- Documento 59 = Plan Amendment v0.2;
- Documento 60 = PASS_WITH_ARCHITECTURAL_DECISIONS;
- Phase B candidate sources = PubMed + ClinicalTrials.gov;
- BVS/LILACS = deferred source debt;
- physical gap para repeated pre-calibration measurement confirmado;
- physical contract autorizado apenas para specification;
- measurement schedule continua não selecionado;
- Phase B authority/execution e migration continuam não autorizados;
- nenhum valor temporal normativo autorizado;
- M3 bloqueado; Fase 5 não iniciada;
- próximo passo: physical contract v0.1 + test plan + gate adversarial em modo alto;
- pausa obrigatória preservada.


## 2026-10-08 — Contrato físico v0.1 de aquisição temporal não normativa

- criado Documento 61 com physical contract candidate;
- criado Documento 62; first adversarial pass = **REVISE**;
- contrato hardenizado para multi-item temporal facts, OpportunityResolution, retry lifecycle, authority resolver, source semantics, target drift, Artifact liveness e schedule reproducibility;
- schedule v0.1 reduzido a finite frozen opportunity set; nenhum scheduler/generator no banco;
- latency passou a ser derivada de MeasurementItemTimepoint, não persistida como segunda verdade;
- contrato não reutiliza `maintenance.contract_epoch`;
- criado Documento 63; final recheck = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- physical schema = ready for migration decision;
- test plan TNO-T01–T90 = ready if migration authorized;
- migration 033 = eligible for separate authorization, ainda não autorizada;
- measurement schedule permanece NOT_SELECTED;
- Phase B authority/execution continuam bloqueadas;
- nenhum valor temporal normativo autorizado;
- M3 bloqueado; Fase 5 não iniciada.


## 2026-10-08 — CP116

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP116.md`;
- ponteiro movido para CP116;
- Documento 61 hardenizado após gate adversarial;
- Documento 62 = REVISE;
- Documento 63 = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- physical schema pronto para migration decision;
- test plan TNO-T01–T90 pronto para implementação se autorizado;
- migration 033 elegível para decisão separada, ainda não autorizada;
- nenhum schedule numérico, Phase B authority ou Phase B execution autorizado;
- nenhum valor temporal normativo autorizado;
- M3 bloqueado; Fase 5 não iniciada;
- próximo passo: decisão de migration 033 / boundary técnico em modo alto;
- pausa obrigatória preservada.


## 2026-10-08 — Autorização da migration 033

- criado `docs/governance/64-autorizacao-boundary-tecnico-migration-033.md`;
- migration 033 = **AUTHORIZED_FOR_IMPLEMENTATION**;
- boundary = infrastructure-only / synthetic-tests-only / zero-real-seed;
- master + fragments 033a–033e adotados, seguindo padrão 031/032;
- fixtures/smoke/full tests separados;
- integração autorizada no workflow canônico `validate-s5.yml`;
- nenhum workflow paralelo;
- `maintenance.contract_epoch` não será reutilizado;
- rebuild-from-zero permanece rollback operacional;
- no-seed e normative-isolation deverão ser testados;
- measurement schedule continua NOT_SELECTED;
- Phase B authority/execution continuam não autorizadas;
- nenhum valor temporal normativo autorizado;
- próximo passo: checkpoint e implementação técnica em modo médio.


## 2026-10-08 — CP117

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP117.md`;
- ponteiro movido para CP117;
- migration 033 autorizada para implementação infrastructure-only;
- boundary técnico fechado em master + fragments 033a–033e;
- synthetic fixtures/smoke/full tests separados;
- integração no workflow canônico validate-s5 autorizada;
- zero-real-seed e normative-isolation obrigatórios;
- SQL ainda não implementado neste checkpoint;
- measurement schedule, Phase B authority/execution e normative temporal values permanecem não autorizados;
- próximo passo: implementação técnica em modo médio;
- pausa obrigatória preservada.


## 2026-10-08 — Blocker da migration 033

- implementação iniciada após CP117;
- criados 033 master, 033a, 033b e 033c;
- guards/lifecycle implementados dentro do boundary;
- descoberto blocker material: `artifact.artifact` não expõe conteúdo do frozen opportunity set ao PostgreSQL;
- igualdade entre Opportunity rows e timestamps congelados não pode ser provada com o schema aprovado atual;
- Documento 65 registra opções A–D;
- recomendação candidata = opportunity_set_payload estruturado em EpochSource, ainda não aprovada;
- implementação suspensa antes de 033d/033e/fixtures/tests/CI;
- migration 033 permanece parcialmente implementada e não validada;
- measurement schedule/Phase B/normative values continuam não autorizados;
- próximo passo exige modo alto.


## 2026-10-08 — CP118

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP118.md`;
- ponteiro movido para CP118;
- migration 033 permanece parcial/não validada;
- implementation blocker = frozen opportunity-set enforcement não representável pelo Artifact metadata-only atual;
- Documento 65 registra opções de schema;
- nenhum workaround foi aplicado em modo médio;
- 033d/033e/fixtures/tests/CI não iniciados;
- measurement schedule e Phase B continuam não autorizados;
- próximo passo: decisão em modo alto;
- pausa obrigatória preservada.


## 2026-10-08 — Frozen opportunity-set schema decision

- criado Documento 66 com decisão de usar o `measurement_schedule_payload` existente como canonical structured frozen opportunity set;
- nenhum novo campo ou tabela necessário;
- Artifact passa a ser provenance-only para schedule definition;
- lifecycle corrigido: Opportunity rows são materializadas em draft antes da authorization;
- authority freshness deve ser posterior/simultânea ao design freeze;
- row extra fora do payload deve falhar no insert;
- payload item sem row deve bloquear authorization;
- criado Documento 67; recheck = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- test plan ampliado para TNO-T01–T100;
- migration 033 continua parcialmente implementada/não validada, mas autorizada a retomar após checkpoint;
- measurement schedule real e Phase B continuam não autorizados.


## 2026-10-08 — CP119

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP119.md`;
- ponteiro movido para CP119;
- frozen opportunity-set blocker resolvido sem nova tabela/coluna;
- measurement_schedule_payload = canonical design snapshot;
- Artifact = provenance-only;
- Opportunity rows passam a ser materializadas em draft;
- authority freshness = required;
- test plan ampliado para TNO-T01–T100;
- migration 033 continua parcial/não validada, mas pode retomar implementação após checkpoint;
- measurement schedule real e Phase B continuam não autorizados;
- próximo passo: modo médio;
- pausa obrigatória preservada.


## 2026-10-08 — Migration 033 technical PASS

- migration 033 master + fragments 033a–033e implementados;
- frozen opportunity-set enforcement corrigido conforme Documentos 66–67;
- synthetic fixtures, smoke tests e TNO-T01–T100 implementados;
- validate-s5 integrado sem workflow paralelo;
- run 214 / `37802083791` = **success**;
- validated HEAD = `6b9efb3a2439aa700fe8b38334995cf008327fb5`;
- TNO-T01–T100 = PASS;
- migration 033 idempotency = PASS;
- rebuild-through-033 = PASS;
- prior regressions = PASS;
- zero-real-seed = PASS;
- normative isolation = PASS;
- evidence artifact ID `11560209688`;
- digest `sha256:fc2909171dfa16f94cccae8cc5bd739b11c6091c4b04bb3ad78136af4ecd0c6b`;
- migration 033 promovida somente como infraestrutura não normativa;
- TOPI real, measurement schedule real e Phase B continuam não autorizados;
- próximo passo exige modo alto para desenho experimental da Phase B.


## 2026-10-08 — CP120

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP120.md`;
- ponteiro movido para CP120;
- migration 033 tecnicamente validada/promovida somente como infraestrutura não normativa;
- TNO-T01–T100, idempotência, rebuild e regressões = PASS;
- CI canônica promovida: run 37802083791 / run number 214;
- evidence artifact 11560209688;
- digest sha256:fc2909171dfa16f94cccae8cc5bd739b11c6091c4b04bb3ad78136af4ecd0c6b;
- TOPI real, schedule real e Phase B continuam não autorizados;
- próximo passo: desenho experimental da Phase B em modo alto;
- pausa obrigatória preservada.


## 2026-10-08 — Phase B finite experimental design for TOPI-N2-DCBTI-01

- Documento 69 especifica finite irregular source-specific opportunity set;
- PubMed = 8 opportunities;
- ClinicalTrials.gov = 6 opportunities;
- candidate observation window = 2026-10-19 through 2026-11-10;
- BVS/LILACS permanece deferred source debt;
- PubMed strategy fixada sem relative-date drift;
- first successful source event definido como epoch baseline acquisition, sem claim de scientific novelty;
- external documentary source facts rechecked em official NLM/ClinicalTrials.gov materials;
- Documento 70 adversarial recheck = **PASS_WITH_ARCHITECTURAL_DECISIONS**;
- identified required ordering: runtime connectivity before immutable EpochSource materialization;
- identified required authority ordering: final Phase B execution authority only after physical design freeze;
- Documento 71 criado como preparation-only authority package;
- preparation authority = PENDING;
- no runtime probe executed;
- no real TOPI row materialized;
- no Phase B execution authority requested;
- no measurement executed;
- no normative temporal value authorized.


## 2026-10-08 — CP121

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP121.md`;
- ponteiro movido para CP121;
- finite Phase B design fechado e rechecked;
- PubMed 8 opportunities; ClinicalTrials.gov 6;
- BVS/LILACS permanece deferred source debt;
- preparation authority package = Documento 71;
- owner decision explicitamente pendente;
- nenhum runtime probe executado;
- nenhuma TOPI real materializada;
- nenhum design freeze físico estabelecido;
- nenhuma Phase B execution authority solicitada;
- nenhum measurement executado;
- nenhum normative temporal value autorizado;
- pausa obrigatória preservada.


## 2026-10-08 — TOPI Phase B preparation PASS

- owner explicitly approved Phase B preparation under Documento 71;
- Documento 72 records preparation authority;
- run 215 / `37806308031` verified PubMed E-utilities and ClinicalTrials.gov API v2 connectivity without target-specific query;
- connectivity artifact `11563182298`, digest `sha256:7f01b41e7156993c547e936e53d7cf161490d5768b120de5051c4722fd74284f`;
- Documento 73 records connectivity PASS;
- controlling plan/source/query/interface/schedule Artifacts frozen with git blob hashes;
- real TOPI-N2-DCBTI-01 Plan v2 and Epoch B1 materialized in draft;
- PubMed = 8 Opportunities;
- ClinicalTrials.gov = 6 Opportunities;
- BVS/LILACS = deferred source debt;
- design_frozen_at = `2026-10-08T13:12:23-03:00`;
- run 216 / `37807367640` = success;
- TOPI-PREP-T01–T30 = PASS;
- rebuild reproducibility = PASS;
- run216 evidence artifact `11563323408`, digest `sha256:3516f2de565655628ab74ecfe5ad0d48fe33658b7ceb9561e61e1802259b12c8`;
- zero operational execution authority rows;
- zero MeasurementEvent;
- Documento 74 records preparation PASS;
- Documento 75 opens exact Phase B execution authority decision;
- Phase B execution remains NOT_AUTHORIZED;
- no normative temporal values authorized.


## 2026-10-08 — CP122

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP122.md`;
- ponteiro movido para CP122;
- TOPI Phase B preparation concluída;
- runtime connectivity verified;
- B1 materializado e congelado em draft;
- design_frozen_at = 2026-10-08T13:12:23-03:00;
- TOPI-PREP-T01–T30 = PASS;
- rebuild PASS;
- Documento 75 criado como único execution-authority package do exact frozen B1;
- execution authority = PENDING;
- zero MeasurementEvent;
- no Phase B execution;
- no normative temporal values;
- pausa obrigatória preservada.


## 2026-10-08 — Phase B B1 execution authority PASS

- owner approval recorded directly in Documento 75;
- decision timestamp `2026-10-08T13:31:42-03:00` is after design freeze `2026-10-08T13:12:23-03:00`;
- migration 034 added to harden activation chronology without modifying migration 033 retrospectively;
- migration 034 requires active started_at before first frozen Opportunity and approved authority at started_at;
- TACT-T01–T08 = PASS;
- migration 034 idempotent re-apply = PASS;
- physical authority materialization added;
- authority UUID `b3150000-0000-0000-0000-000000000001`;
- TOPI-AUTH-T01–T15 = PASS;
- B1 state = `authorized_non_normative`;
- started_at remains NULL;
- MeasurementEvent count = 0;
- OpportunityResolution count = 0;
- run 218 / `37815729503` = success;
- validated HEAD `01c7a72d630fb5fb5c8f6eda8c87fdddc8268bb1`;
- rebuild-through-034 and authority rebuild = PASS;
- evidence artifact `11567660235`;
- digest `sha256:736cb0f552d944bd1e8506a79e48f7dba1f69278bde01ea3d1b5fd554a007fa0`;
- Documento 76 records authority PASS;
- activation remains blocked until 2026-10-19 08:00 -03;
- no normative temporal values authorized.


## 2026-10-08 — CP123

- continuity pointer moved to CP123;
- B1 remains authorized_non_normative and not active;
- zero MeasurementEvent;
- next operational window: 2026-10-19, 08:00–09:00 -03, subject to live preflight;
- mandatory pause preserved.


## 2026-10-08 — B1 activation preflight readiness

- migration 035 adds deterministic read-only activation preflight;
- APF-T01–T13 = PASS;
- B1 pre-start state = WAIT;
- eligible activation-window state = PASS;
- at first Opportunity boundary state = FAIL / EXPIRED_NOT_EXECUTED;
- preflight proven non-mutating;
- run 219 / `37819755672` = success;
- validated HEAD `830fcad1e79b237c5c672c5bf8e19aad66d2711f`;
- evidence artifact `11568343046`;
- digest `sha256:73f147fca89833f944b1bbb55fda324afa005bd0f17e9ea3b29fdc46810d906b`;
- Documento 77 creates activation runbook;
- activation SQL intentionally not created in advance;
- B1 remains authorized_non_normative with started_at NULL and zero MeasurementEvent.


## 2026-10-08 — CP124

- continuity pointer moved to CP124;
- deterministic live activation preflight validated;
- current B1 preflight = WAIT;
- eligible-window preflight = PASS;
- first-Opportunity boundary = FAIL / EXPIRED_NOT_EXECUTED;
- activation SQL intentionally deferred until live PASS;
- B1 remains authorized_non_normative;
- started_at NULL;
- zero MeasurementEvent;
- zero OpportunityResolution;
- next valid operational act is 2026-10-19 between 08:00 and 09:00 -03;
- pause preserved.


## 2026-10-08 — Contrato do primeiro measurement real do B1

### Adicionado

- Documento 78 — contrato operacional do primeiro measurement real e plano de harness sintético pós-activation.

### Decisões

- activation e measurement permanecem eventos distintos;
- primeira observação bem-sucedida de cada source será baseline acquisition;
- aggregate inicial usa `novelty_state=not_applicable` e `new_identifier_count=NULL`;
- `new_to_epoch` não implica scientific novelty;
- missed Opportunity não gera MeasurementEvent fictício;
- failure attribution exige base factual e Artifact quando requerido pelo schema;
- nenhum MeasurementEvent cria UpdateSignal, cadence, SLA, MonitorCycle ou mudança científica automática;
- schema atual 033b/033c é suficiente; nenhuma migration nova foi autorizada;
- suite sintética FM-T01–T24 será implementada antes da primeira execução real;
- harness sintético deve provar não mutação do B1 real.


## 2026-10-08 — Hardening da semântica do primeiro measurement

### Identificado

- durante a preparação de FM-T01–T24, o schema atual não conseguiu provar integralmente FM-T06/FM-T08;
- `novelty_state=not_applicable` pode coexistir fisicamente com `new_identifier_count` não-NULL;
- não há distinção relacional entre o primeiro completed event da source e completed events subsequentes;
- completed event não exige fisicamente `failure_attribution=not_applicable`.

### Decisão

- Documento 79 criado;
- contrato metodológico do Documento 78 permanece vigente;
- apenas a conclusão `NEW_SCHEMA_MIGRATION_REQUIRED = NO` do Documento 78 foi supersedida;
- migration 036 passa a ser necessária para hardening aditivo;
- baseline aggregate será source-specific;
- primeiro completed event por epoch_source exigirá `novelty_state=not_applicable`, `new_identifier_count=NULL` e `failure_attribution=not_applicable`;
- completed events subsequentes não poderão usar `novelty_state=not_applicable`;
- migrations 033–035 não serão reescritas;
- B1 permanece sem MeasurementEvent e sem OpportunityResolution.


## 2026-10-08 — CP126

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP126.md`;
- ponteiro movido para CP126;
- Documento 79 promovido como decisão arquitetural;
- contrato metodológico do Documento 78 preservado;
- conclusão técnica de ausência de migration nova supersedida;
- migration 036 requerida para hardening da baseline aggregate source-specific;
- FM-T06/FM-T08 permanecem bloqueados até implementação;
- B1 continua authorized_non_normative com started_at NULL;
- zero MeasurementEvent;
- zero OpportunityResolution;
- próximo passo em modo médio;
- pausa obrigatória preservada.


## 2026-10-08 — Migration 036 e FM-T01–T24 PASS

- migration 036 implementa hardening aditivo da semântica do primeiro measurement;
- primeiro completed event por epoch_source exige baseline aggregate com `novelty_state=not_applicable`, `new_identifier_count=NULL` e `failure_attribution=not_applicable`;
- completed subsequente não pode usar `novelty_state=not_applicable`;
- fixtures sintéticas TNO alinhadas ao contrato;
- `database/f4-temporal-first-measurement-tests.sql` adiciona FM-T01–T24;
- harness usa namespace sintético, rollback integral e nenhuma chamada de rede;
- FM-T01–T24 = PASS;
- migration 036 idempotency = PASS;
- rebuild-through-036 = PASS;
- regressões completas = PASS;
- B1 real permanece authorized_non_normative, started_at NULL, zero MeasurementEvent e zero OpportunityResolution;
- run 222 / `37829798269` = success;
- artifact `11572917207`;
- digest `sha256:a5d01a58f60e1a4424c24753d9a65290a18443408525ebfd2e53081d1e03f347`;
- run intermediário 220 falhou durante estado incremental fixture/test e não foi promovido;
- Documento 80 registra o resultado técnico.


## 2026-10-08 — CP127

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP127.md`;
- ponteiro movido para CP127;
- migration 036 tecnicamente validada;
- FM-T01–T24 = PASS;
- idempotência e rebuild-through-036 = PASS;
- run 222 promovido como evidência canônica;
- artifact `11572917207`, digest `sha256:a5d01a58f60e1a4424c24753d9a65290a18443408525ebfd2e53081d1e03f347`;
- B1 permanece authorized_non_normative, started_at NULL, zero MeasurementEvent e zero OpportunityResolution;
- nenhuma execução real de source;
- próximo ato irreversível permanece na janela de activation de 19/10;
- pausa obrigatória preservada.


## 2026-10-08 — Auditoria de readiness pré-execução do B1

- Documento 81 criado;
- pacote frozen de Plan/design/source/query/interface/schedule verificado;
- activation path = READY;
- first-measurement path = READY;
- migration 036 + FM-T01–T24 + idempotência + rebuild permanecem PASS;
- BVS/LILACS permanece deferred source debt;
- nenhum schedule/cron de activation existe;
- detectado gap de retenção: artifacts S5 de 30 dias expirariam antes do review boundary de 10/11;
- `.github/workflows/validate-s5.yml` alterado para `retention-days: 60`;
- run 223 / `37830560002` = success;
- artifact de longa retenção `11573131877`;
- digest `sha256:8eb1763d0b21a06628766a89c26019a7e1e8eb2beaa549ae8616b63f4dc1247d`;
- expiry `2026-12-07T19:16:09Z`, cobrindo o review boundary;
- B1 permanece authorized_non_normative, started_at NULL, zero MeasurementEvent e zero OpportunityResolution;
- nenhum source query real executado.


## 2026-10-08 — CP128

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP128.md`;
- ponteiro movido para CP128;
- pre-execution readiness = PASS;
- Documento 81 promovido;
- S5 artifact retention = 60 days;
- run 223 / `37830560002` = success;
- artifact `11573131877` expira em 2026-12-07, além do review boundary do B1;
- B1 permanece authorized_non_normative, started_at NULL, zero MeasurementEvent e zero OpportunityResolution;
- nenhum source query real executado;
- próximo ato irreversível permanece na janela de 19/10 em modo alto;
- pausa obrigatória preservada.


## 2026-10-08 — Defeito de parametrização ClinicalTrials.gov detectado antes da execução

- revisão para elaboração do runbook identificou que a parametrização exata ClinicalTrials.gov não foi realmente congelada antes da materialização do EpochSource, apesar da precondition dos Documentos 69–70;
- o artifact `clinicaltrials-interface-v1.json` registra uso de `query.cond/query.term`, mas não define a decomposição exata;
- nenhuma query target-specific foi executada para investigar o defeito;
- Documento 82 criado em modo alto;
- claim de readiness do CP128 supersedido para o aspecto de execution package;
- activation do B1 atual passa a ser governance-blocked;
- correção in-place do artifact e runbook-only patch foram rejeitados por quebra de provenance/design freeze;
- arquitetura selecionada: replacement Epoch `B1R1` sob o mesmo Plan v2;
- mesmos start/review boundaries e mesmos 14 timestamps serão preservados;
- normalized ClinicalTrials.gov request candidate: `query.cond=insomnia` + `query.term=(digital CBT OR digital CBT-I OR internet CBT-I)`, JSON, paginação completa;
- B1R1 ainda não foi criado;
- B1 atual não foi invalidado;
- nova corrective preparation authority explícita é obrigatória antes de qualquer correção física;
- zero MeasurementEvent e zero OpportunityResolution preservados.


## 2026-10-08 — CP129

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP129.md`;
- ponteiro movido para CP129;
- Documento 82 promovido;
- current B1 activation governance-blocked;
- CP128 readiness claim superseded para execution readiness;
- replacement Epoch B1R1 selecionado como corrective architecture;
- same boundaries/opportunity timestamps preservados como requisito;
- nenhuma query target-specific executada;
- current B1 não invalidado;
- B1R1 não criado;
- corrective preparation authority explícita requerida;
- zero MeasurementEvent e zero OpportunityResolution preservados.


## 2026-10-08 — Corrective preparation B1R1 concluída

- owner aprovou explicitamente corrective preparation do Documento 82;
- Documento 83 registra a authority de preparação;
- novo probe não target-specific executado antes da materialização;
- run 224 / `37855302262` = success;
- PubMed connectivity = VERIFIED;
- ClinicalTrials.gov API v2 = VERIFIED / apiVersion 2.0.5;
- artifact `11583468584`, digest `sha256:c0d933ca42961e1f0605751544e603dac33039b1c3d1476dbe187c65925f2e52`;
- criados artifacts B1R1: measurement design, PubMed interface v2, ClinicalTrials query v2 e interface v2;
- B1 original invalidado com started_at NULL, zero MeasurementEvent e zero OpportunityResolution;
- B1R1 materializado como draft sob Plan v2;
- boundaries e 14 timestamps preservados sem sliding;
- B1R1 design_frozen_at = `2026-10-08T19:48:20-03:00`;
- B1R1-T01–T24 = PASS;
- run 229 / `37855834411` = success;
- artifact `11583902320`, digest `sha256:77066bb64d4fa3110686027f552f69366702a4c72d53e45e188c7df6d7ff89e2`;
- rebuild termina com B1 invalidated e B1R1 draft;
- Documento 84 registra o resultado;
- Documento 85 criado como novo pacote de execution authority;
- B1R1 execution authority permanece PENDING;
- nenhuma target-specific query ou MeasurementEvent executado.


## 2026-10-08 — CP130

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP130.md`;
- ponteiro movido para CP130;
- corrective preparation B1R1 consolidada;
- B1 invalidated without execution;
- B1R1 draft_frozen com design_frozen_at `2026-10-08T19:48:20-03:00`;
- run 224 connectivity PASS;
- run 229 materialization/rebuild PASS;
- Documento 84 registra resultado;
- Documento 85 solicita nova execution authority específica do B1R1;
- zero MeasurementEvent e zero OpportunityResolution preservados;
- activation continua não autorizada;
- pausa obrigatória preservada.


## 2026-10-08 — B1R1 execution authority approved and validated

- owner approved exact Documento 85 execution authority gate;
- Documento 86 records factual owner decision at `2026-10-08T20:26:21-03:00`;
- decision occurred after B1R1 design freeze `2026-10-08T19:48:20-03:00`;
- physical authority UUID `b3150000-0000-0000-0000-000000000002`;
- decision Artifact UUID `b3000000-0000-0000-0000-000000000017`;
- B1R1 transitioned `draft → authorized_non_normative`;
- original B1 remains invalidated;
- B1R1 started_at remains NULL;
- B1R1-AUTH-T01–T20 = PASS;
- deterministic activation preflight for B1R1 = WAIT now / PASS at 08:00 and 08:30 / FAIL at 09:00 on 19/10;
- run 232 / `37859791833` = success;
- artifact `11585626965`;
- digest `sha256:ea7b831fa6b0d8c2547bb5763e8c0cf0072c6dcabac4e279dd4d7bf10266a0a6`;
- rebuild ends with B1 invalidated and B1R1 authorized_non_normative, started_at NULL, zero MeasurementEvent;
- Documento 87 records result;
- activation remains a separate future act.


## 2026-10-08 — CP131

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP131.md`;
- ponteiro movido para CP131;
- B1R1 execution authority aprovada e validada;
- B1 permanece invalidated;
- B1R1 = authorized_non_normative;
- B1R1 started_at = NULL;
- B1R1-AUTH-T01–T20 = PASS;
- run 232 / `37859791833` = success;
- artifact `11585626965`;
- digest `sha256:ea7b831fa6b0d8c2547bb5763e8c0cf0072c6dcabac4e279dd4d7bf10266a0a6`;
- rebuild = PASS;
- zero MeasurementEvent e zero OpportunityResolution preservados;
- activation continua pendente da janela de 19/10 em modo alto;
- pausa obrigatória preservada.


## 2026-10-08 — Runbook operacional das medições reais do B1R1

- criado `docs/governance/88-runbook-operacional-medicoes-reais-b1r1.md`;
- runbook deriva exclusivamente de regras/schema/artifacts já aprovados;
- nenhuma nova decisão metodológica ou migration foi criada;
- PubMed execution path formalizado com ESearch/db=pubmed/frozen term/retmode=json/retmax=10000;
- ClinicalTrials.gov execution path formalizado com query.cond/query.term, pageSize=10 e paginação completa;
- baseline aggregate source-specific, counts, items, timepoints, failure attribution, retries e resolutions documentados;
- anti-backfill, clock discipline e regra de não improvisação explicitados;
- B1R1 permanece authorized_non_normative, started_at NULL;
- zero MeasurementEvent e zero OpportunityResolution preservados;
- nenhuma source query target-specific executada.


## 2026-10-08 — CP132

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP132.md`;
- ponteiro movido para CP132;
- Documento 88 promovido como runbook operacional das medições reais do B1R1;
- nenhuma nova semântica ou migration introduzida;
- B1R1 permanece authorized_non_normative, started_at NULL;
- zero MeasurementEvent e zero OpportunityResolution preservados;
- nenhuma query target-specific executada;
- activation continua pendente da janela de 19/10;
- pausa obrigatória preservada.


## 2026-10-08 — Protocolo de review/encerramento B1R1 pré-especificado

- criado `docs/governance/89-protocolo-review-encerramento-b1r1.md`;
- review boundary permanece `2026-11-10T18:00:00-03:00`;
- completion física exige completed_at >= review boundary, target current, zero Opportunities irresolvidas e zero deviations materialmente bloqueantes;
- protocolo pré-especifica accounting, missingness, failures, identifiers, timepoints, latency, effort, deviations e source debt;
- nenhum threshold de suficiência ou minimum-N foi criado;
- nenhum favorable stopping ou automatic extension autorizado;
- B1R1 review não equivale a READY_FOR_CALIBRATION;
- Calibration Dossier não foi aberto;
- B1R1 permanece authorized_non_normative, started_at NULL;
- zero MeasurementEvent e zero OpportunityResolution preservados.


## 2026-10-08 — CP133

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP133.md`;
- ponteiro movido para CP133;
- Documento 89 promovido como protocolo pré-especificado de review/encerramento do B1R1;
- nenhum threshold, minimum-N, favorable stopping ou automatic extension introduzido;
- review permanece não iniciado;
- Calibration Dossier permanece fechado;
- B1R1 permanece authorized_non_normative, started_at NULL;
- zero MeasurementEvent e zero OpportunityResolution preservados;
- activation segue pendente da janela de 19/10;
- pausa obrigatória preservada.


## 2026-10-08 — Decision tables de contingência B1R1

- criado `docs/governance/90-decision-tables-contingencias-b1r1.md`;
- activation WAIT/PASS/FAIL e expiry pré-especificados;
- contingências PubMed e ClinicalTrials.gov mapeadas aos status/attributions/deviations existentes;
- retries, missed Opportunities e closure states existentes formalizados;
- identificado explicitamente que partial sem completed posterior não possui closure state físico próprio e exige retorno a modo alto se precisar encerramento definitivo;
- query/interface/source-scope drift não pode ser absorvido silenciosamente;
- nenhuma nova migration/schema/authority criada;
- B1R1 permanece authorized_non_normative, started_at NULL;
- zero MeasurementEvent e zero OpportunityResolution preservados.


## 2026-10-08 — CP134

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP134.md`;
- ponteiro movido para CP134;
- Documento 90 promovido como decision tables de contingência do B1R1;
- nenhuma expansão de schema/migration/authority;
- B1R1 permanece authorized_non_normative, started_at NULL;
- zero MeasurementEvent e zero OpportunityResolution preservados;
- activation continua pendente da janela de 19/10;
- pausa obrigatória preservada.


## 2026-10-08 — Runbook de live activation B1R1

- criado `docs/governance/91-runbook-live-activation-b1r1.md`;
- Documento 91 passa a ser o runbook operacional corrente para activation do replacement B1R1;
- Documento 77 permanece preservado como runbook histórico do B1 original;
- runbook formaliza Freshness Gate, factual clock, live preflight, activation Artifact, SQL factual pós-PASS e post-activation validation;
- activation SQL e Artifact factual continuam não criados antecipadamente;
- B1R1 permanece authorized_non_normative, started_at NULL;
- zero MeasurementEvent e zero OpportunityResolution preservados.


## 2026-10-08 — CP135

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP135.md`;
- ponteiro movido para CP135;
- Documento 91 promovido como runbook operacional corrente de live activation do B1R1;
- Documento 77 preservado como histórico;
- nenhum activation Artifact ou SQL factual criado antecipadamente;
- B1R1 permanece authorized_non_normative, started_at NULL;
- zero MeasurementEvent e zero OpportunityResolution preservados;
- activation continua pendente da janela de 19/10 em modo alto;
- pausa obrigatória preservada.


## 2026-10-08 — Pacote operacional do dia 19 validado

- criado `database/f4-topi-n2-dcbti-b1r1-live-preflight-readonly.sql`;
- criado `docs/governance/92-pacote-operacional-dia-19-b1r1.md`;
- live preflight capture usa `BEGIN TRANSACTION READ ONLY` e `ROLLBACK`;
- CI compara estado antes/depois e prova zero mutation de B1R1, MeasurementEvent e OpportunityResolution;
- run 233 / `37861733122` = success;
- artifact `11586227719`;
- digest `sha256:7e10af6697bd692cf8e078e2916de03f5b4f0a2b25f71e7eebab4c78529b6957`;
- rebuild = PASS;
- nenhum activation fact ou source execution foi criado.


## 2026-10-08 — CP136

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP136.md`;
- ponteiro movido para CP136;
- Documento 92 promovido;
- live preflight capture SQL validado como read-only e zero-mutation;
- run 233 / `37861733122` = success;
- artifact `11586227719`;
- digest `sha256:7e10af6697bd692cf8e078e2916de03f5b4f0a2b25f71e7eebab4c78529b6957`;
- B1R1 permanece authorized_non_normative, started_at NULL;
- activation continua pendente de 19/10;
- pausa obrigatória preservada.


## 2026-10-08 — Templates de activation e pós-validação B1R1

- criado `database/f4-topi-n2-dcbti-b1r1-post-activation-readonly.sql`;
- criado `docs/governance/93-template-activation-checkpoint-b1r1.md`;
- template contém somente valores estáticos e placeholders; nenhum factual started_at/preflight result foi preenchido;
- post-activation capture usa transaction READ ONLY e ROLLBACK;
- run 234 / `37862383146` = success;
- artifact `11587035724`;
- digest `sha256:34a8cb17bd339e9cba9986ea11a9e16af672434815c65f672a6255e4500f276d`;
- live preflight read-only e post-activation read-only = PASS;
- rebuild = PASS;
- nenhum activation fact ou MeasurementEvent criado.


## 2026-10-08 — CP137

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-08_CP137.md`;
- ponteiro movido para CP137;
- Documento 93 promovido como template não factual;
- post-activation capture read-only validado;
- run 234 / `37862383146` = success;
- artifact `11587035724`;
- digest `sha256:34a8cb17bd339e9cba9986ea11a9e16af672434815c65f672a6255e4500f276d`;
- nenhum started_at, activation Artifact factual ou activation SQL factual foi antecipado;
- zero MeasurementEvent e zero OpportunityResolution preservados;
- pausa obrigatória preservada.


## 2026-10-08/09 — Pacote da primeira measurement PubMed B1R1

- criado `database/f4-topi-n2-dcbti-b1r1-first-pubmed-precheck-readonly.sql`;
- criado `docs/governance/94-pacote-primeira-measurement-pubmed-b1r1.md`;
- precheck captura active state, authority, target, resolution, prior attempts, prior completed source events, expected attempt_no e baseline semantics;
- antes da activation o resultado esperado/validado é `NOT_READY`;
- first completed PubMed semantics permanecem `novelty_state=not_applicable`, `new_identifier_count=NULL`, `failure_attribution=not_applicable`;
- run 236 / `37864644053` = success;
- artifact `11586984803`;
- digest `sha256:e66154c429e25defcb1da91ee96e3bdbc2b38fba16cc74c85e858f724f3292a8`;
- zero mutation e rebuild = PASS;
- nenhuma query PubMed real ou MeasurementEvent foi executado.


## 2026-10-09 — CP138

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-09_CP138.md`;
- ponteiro movido para CP138;
- Documento 94 promovido;
- first PubMed precheck read-only validado;
- run 236 / `37864644053` = success;
- artifact `11586984803`;
- digest `sha256:e66154c429e25defcb1da91ee96e3bdbc2b38fba16cc74c85e858f724f3292a8`;
- nenhuma query PubMed target-specific ou MeasurementEvent executado;
- pausa obrigatória preservada.


## 2026-10-08/09 — Pacote da primeira measurement ClinicalTrials.gov B1R1

- criado `database/f4-topi-n2-dcbti-b1r1-first-clinicaltrials-precheck-readonly.sql`;
- criado `docs/governance/95-pacote-primeira-measurement-clinicaltrials-b1r1.md`;
- precheck captura active state, authority, target, resolution, prior attempts, prior completed source events, expected attempt_no e baseline semantics;
- antes da activation/10:30 o resultado esperado/validado é `NOT_READY`;
- first completed ClinicalTrials.gov semantics permanecem source-specific: `novelty_state=not_applicable`, `new_identifier_count=NULL`, `failure_attribution=not_applicable`;
- paginação completa via nextPageToken/pageToken permanece requisito de completed;
- run 237 / `37865221303` = success;
- artifact `11588041164`;
- digest `sha256:b001ccb1edcc18a91d7327c9c3298b6355d3a4560e9b50924c2ab07b57a9ef54`;
- zero mutation e rebuild = PASS;
- nenhuma query target-specific ClinicalTrials.gov ou MeasurementEvent foi executada.


## 2026-10-09 — CP139

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-09_CP139.md`;
- ponteiro movido para CP139;
- Documento 95 promovido;
- first ClinicalTrials.gov precheck read-only validado;
- run 237 / `37865221303` = success;
- artifact `11588041164`;
- digest `sha256:b001ccb1edcc18a91d7327c9c3298b6355d3a4560e9b50924c2ab07b57a9ef54`;
- nenhuma query target-specific ClinicalTrials.gov ou MeasurementEvent executado;
- pausa obrigatória preservada.


## 2026-10-09 — Template de persistência e post-readout das primeiras measurements

- criado `database/f4-topi-n2-dcbti-b1r1-first-measurements-postreadout-readonly.sql`;
- criado `docs/governance/96-template-persistencia-postreadout-primeiras-measurements-b1r1.md`;
- post-readout cobre PubMed #1 e ClinicalTrials.gov #1 e reconcilia replay, event detail, items, timepoints, artifacts, deviations e resolutions;
- run 239 falhou apenas por coluna read-only incorreta `observation_deviation_uuid`; nenhuma mutation ocorreu;
- corrigido para o schema físico real `deviation_uuid` e demais campos reais;
- run 240 / `37865666856` = success;
- artifact `11587648764`;
- digest `sha256:e6a6d891c257172a3aafb47e1caf3a31ec77e0636a68f344f6f06b1dd252047d`;
- zero mutation e rebuild = PASS;
- nenhum MeasurementEvent factual ou source query real foi executado.


## 2026-10-09 — CP140

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-09_CP140.md`;
- ponteiro movido para CP140;
- Documento 96 promovido;
- post-readout read-only das primeiras measurements validado;
- run 240 / `37865666856` = success;
- artifact `11587648764`;
- digest `sha256:e6a6d891c257172a3aafb47e1caf3a31ec77e0636a68f344f6f06b1dd252047d`;
- run 239 marcado como intermediário não canônico por erro de coluna em query read-only;
- nenhuma measurement real ou source query executada;
- pausa obrigatória preservada.


## 2026-10-09 — Pacote das Opportunities subsequentes B1R1

- criado `database/f4-topi-n2-dcbti-b1r1-subsequent-opportunities-readiness-readonly.sql`;
- criado `docs/governance/97-pacote-opportunities-subsequentes-b1r1.md`;
- matriz cobre exatamente 12 Opportunities posteriores às primeiras Opportunities das duas sources;
- completed semantics é source-specific e depende de completed anterior na própria source;
- `BASELINE_IF_NO_PRIOR_COMPLETED` permanece válido quando a primeira Opportunity da source não tiver completed;
- `SUBSEQUENT_COMPLETED` exige novelty factual diferente de not_applicable;
- run 241 / `37866002057` = success;
- artifact `11588596135`;
- digest `sha256:bc27df73f525774bd43c5484b841d3d72f245c23836820904e4d80ebf7236cff`;
- 12 Opportunities = NOT_READY no estado pré-activation;
- zero mutation e rebuild = PASS;
- nenhuma source query ou MeasurementEvent factual foi executado.


## 2026-10-09 — CP141

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-09_CP141.md`;
- ponteiro movido para CP141;
- Documento 97 promovido;
- matriz read-only das 12 Opportunities subsequentes validada;
- run 241 / `37866002057` = success;
- artifact `11588596135`;
- digest `sha256:bc27df73f525774bd43c5484b841d3d72f245c23836820904e4d80ebf7236cff`;
- all 12 subsequent Opportunities = NOT_READY no estado pré-activation;
- baseline/subsequent completed semantics source-specific preservadas;
- nenhuma query real ou MeasurementEvent executado;
- pausa obrigatória preservada.


## 2026-10-09 — Audit de prontidão pré-19/10 B1R1

- criado `database/f4-topi-n2-dcbti-b1r1-pre-day19-readiness-readonly.sql`;
- criado `docs/governance/98-audit-prontidao-pre-dia19-b1r1.md`;
- audit separa readiness preparatória de autorização temporal de activation;
- estado esperado antes da janela permanece `ACTIVATION_WINDOW=WAIT`;
- `PREPARATION_READY` exige zero blocker não temporal;
- blobs congelados v2 foram revalidados no GitHub;
- run 243 falhou somente por coluna `check_state` inexistente; zero mutation;
- corrigido para `check_status`;
- run 244 / `37926218841` = success;
- artifact `11613929240`;
- digest `sha256:822f753a91f4aefc00f92d5f2c3c1623ed0a0d89694e3144ab5e08d78eaf80d0`;
- preparation ready, activation window WAIT, zero mutation e rebuild = PASS;
- nenhuma activation ou source query factual executada.


## 2026-10-09 — CP142

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-09_CP142.md`;
- ponteiro movido para CP142;
- Documento 98 promovido;
- audit pré-19/10 = PREPARATION_READY;
- activation window permanece WAIT;
- run 244 / `37926218841` = success;
- artifact `11613929240`;
- digest `sha256:822f753a91f4aefc00f92d5f2c3c1623ed0a0d89694e3144ab5e08d78eaf80d0`;
- run 243 classificado como intermediário não canônico por erro de coluna em query read-only;
- nenhuma activation, source query ou MeasurementEvent factual executado;
- pausa obrigatória preservada.


## 2026-10-09 — Desenho do harness integrado sintético pré-19/10 (Fase 4)

- criado `docs/governance/99-desenho-harness-integrado-sintetico-pre-dia19-b1r1.md`;
- reconhecida a cobertura ponta a ponta sintética parcial já existente em `f4-temporal-observation-fixtures.sql`;
- ampliado o desenho para integração de duas sources artificiais, quatro Opportunities, preflight/activation, failure/retry, first-completed baselines independentes, item/timepoint, Event Artifacts, resolutions e review sintético;
- código SQL e integração CI ainda NÃO implementados; ISE-T01–T24 são identificadores planejados, não PASS;
- execução futura restrita a identidades sintéticas e `BEGIN`/`ROLLBACK`, sem HTTP, sem dados factuais, sem novas migrations;
- B1R1 real permanece autorizado, não ativado, com zero MeasurementEvent/Resolution.

## 2026-10-09 — CP143

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-09_CP143.md`;
- ponteiro movido para CP143;
- design do Documento 99 registrado em modo alto;
- validação técnica do novo harness pendente;
- run 244 permanece prova prévia do CP142, não do novo ensaio;
- próxima etapa candidata: implementação de harness e CI em modo médio após Freshness Gate e novo `Prossiga`;
- pausa obrigatória preservada.


## 2026-10-09 — Harness integrado sintético dual-source validado

- implementado `database/f4-temporal-integrated-synthetic-harness-tests.sql`;
- integrado ao workflow `.github/workflows/validate-s5.yml` no step `F4-ISE`;
- run 245 / `37933007291` = success no HEAD técnico `af5595d14647df51d076d64081bec1d6a5328c22`;
- ISE-T01–T24 = 24/24 PASS no log real; rollback, fingerprints B1/B1R1 e ausência de resíduos = PASS;
- artifacts 11616374106 / sha256:ccccba178c51d71f21c56c878c02c333e677e4ae76e14ce087faececd2fe7bb4;
- PRE_DAY19_READINESS, rebuild S5 e B1R1-AUTH-REBUILD PASS;
- resultado documentado em `docs/governance/100-resultado-harness-integrado-sintetico-pre-dia19-b1r1.md`;
- nenhum HTTP/source request factual, nenhuma ativação B1R1, nenhuma migration.
 
## 2026-10-09 — CP144

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-09_CP144.md`;
- README/pointer e STATE promovidos a CP144;
- Documento 100 = TECHNICALLY_VALIDATED / SYNTHETIC_ONLY;
- próximo bloco opcional: revisão de escopo em modo alto para contratos offline das respostas PubMed e ClinicalTrials.gov;
- preservados WAIT pré-19/10, B1 invalidated, B1R1 authorized_non_normative, started_at NULL, zero events/resolutions, M3 bloqueado e Fase 5 não iniciada;
- pausa obrigatória preservada.


## 2026-10-09 — Decisão de escopo para validadores offline de respostas das fontes

- criado `docs/governance/101-decisao-escopo-contratos-offline-respostas-pubmed-clinicaltrials-b1r1.md`;
- alcance delimitado a request-contract identity, parsing ESearch/CT.gov v2, cardinalidade, duplicates, paginação, tokens, payloads inesperados, fail-closed e relatório técnico offline;
- matriz proposta: OFF-P01–P12, OFF-C01–C16, OFF-X01–X06 (34 casos planejados, não executados);
- vedados HTTP target-specific, DB writes, novos enums, migrations, alterações de artifacts congelados, semântica normativa e criação de MeasurementEvent factual;
- run ISE 245 permanece canônica para validação sintética anterior, não para os testes offline ainda não implementados.

## 2026-10-09 — CP145

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-09_CP145.md`;
- pointer/STATE/CHANGELOG reconciliados com CP145;
- F4_OFFLINE_SOURCE_SCOPE = APPROVED_FOR_SYNTHETIC_DEVELOPMENT;
- F4_OFFLINE_SOURCE_IMPLEMENTATION = NOT_STARTED;
- F4_OFFLINE_SOURCE_CI_PROOF = NOT_AVAILABLE;
- próximo passo operacional: modo médio, novo Freshness Gate, implementação offline e validação CI;
- B1 invalidated, B1R1 authorized_non_normative e não ativo, zero MeasurementEvents/OpportunityResolutions factuais, activation pré-19/10 WAIT;
- pausa obrigatória preservada.


## 2026-10-09 — Contratos offline de resposta de fontes validados

- implementados `scripts/temporal_source_offline_contracts.py` e `scripts/validate_temporal_source_offline_contracts.py`;
- `tests/fixtures/f4-temporal-sources-offline/README.md` registra apenas fixtures sintéticas geradas em memória;
- integrados 34 casos offline à CI S5, com 12 PubMed, 16 CT.gov, 6 transversais;
- run 246 falhou por erro de inserção YAML antes da execução de jobs, corrigido;
- run 247 intermediária anterior à correção Git blob hash, não canônica;
- run **248** / `37935448109` = success, HEAD `6db14ba5107062bec6afa69607c4ff23b23acf7a`;
- 34/34 PASS nos logs, F4-ISE PASS, pre-Day19 readiness PASS/WAIT/zero mutation, rebuild PASS;
- artifact 11617672877 / digest sha256:77e26b176458ec70f82333c1ea5149269b2a4ec641c7eb580741876dff7c494d;
- resultado consolidado em `docs/governance/102-resultado-validacao-contratos-offline-fontes-b1r1.md`;
- nenhuma request factual, migration, alteração congelada ou MeasurementEvent B1R1.

## 2026-10-09 — CP146

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-09_CP146.md`;
- ponteiro e STATE atualizados para CP146;
- novo status: F4_OFFLINE_SOURCE_IMPLEMENTATION=DONE, F4_OFFLINE_SOURCE_CI_PROOF=PASS;
- run 248 canônica para validador offline; ISE anterior permanece validado;
- próximo bloco opcional: gate adversarial read-only de integração, sujeito a modo alto e novo Prossiga;
- B1R1 autorizado, não ativo, activation WAIT até 19/10, zero eventos/resolutions; M3 blocked, Phase 5 not started;
- pausa obrigatória preservada.


## 2026-10-09 — Validação do hardening de identidade e proveniência offline

- parser offline verifica cinco artefatos congelados contra Git blob SHA real calculado de bytes em disco;
- hash/JSON/query divergente bloqueia completude técnica, sem alterar contratos;
- provenance `generated_in_memory` explícita e `evidence_paths=[]`; nenhuma referência a arquivo de fixture JSON inexistente;
- novos casos adversariais OFF-A01–A10; suite offline 44/44 PASS;
- CI canônica run 252 / `37939324857` = success, HEAD técnico `dbcc79f69bb3ed07306cee5fc05b25eed9bfb2e1`;
- job 113849349502; artifact 11621145703; digest sha256:0aff81c4bf96f477630e40a14f24f040a7820650c5d82d8d1f446b3db50ffb29;
- F4-ISE 24/24 PASS, B1R1 pre-day19 WAIT/zero mutation, rebuild PASS;
- resultado documentado no `docs/governance/103-resultado-hardening-identidade-proveniencia-contratos-offline-b1r1.md`;
- sem HTTP científico, mutation factual, nova migration ou alteração nos frozen artifacts.

## 2026-10-09 — CP147

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-09_CP147.md`;
- ponteiro e STATE atualizados para CP147;
- hardening sintético validado, nenhuma ponte automática parser → MeasurementEvent;
- B1R1 autorizado e não ativado, M3 blocked e Fase 5 not started;
- pausa obrigatória preservada.

## 2026-10-19 — Impedimento operacional de infraestrutura B1R1 (Documento 104)

- Freshness Gate CP147/HEAD `d53640c76d69755f3c48ae0a39109c545f9b4bef` = documentalmente consistente;
- relógio factual America/Recife 08:00:32 e 08:07:32 confirmou janela aberta nos respectivos instantes;
- usuário declarou ausência de PostgreSQL persistente operacional; a CI usa serviço efêmero, impróprio como datastore factual;
- live preflight read-only não foi executado em instância operacional; aggregate e checks individuais não foram afirmados;
- não houve activation, MeasurementEvent, OpportunityResolution, target-specific request ou mutation factual;
- Documento 104 registra blocker, requisitos de infraestrutura persistente e contingência caso a janela expire;
- CP147 e run 252 preservados como evidência sintética, sem promoção à evidência operacional.

## 2026-10-19 — CP148

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP148.md`; pointer e STATE reconciliados com CP148;
- `F4_OPERATIONAL_INFRASTRUCTURE=BLOCKED_NO_PERSISTENT_POSTGRES`;
- `B1R1_LIVE_PREFLIGHT=NOT_EXECUTED`, `B1R1_ACTIVATION=NOT_PERFORMED`;
- expiração não foi declarada antes das 09:00; novos horários/epoch exigem decisão separada;
- próximo bloco: gate arquitetural de banco operacional persistente, somente com `Prossiga`; pausa obrigatória.

## 2026-10-19 — Gate arquitetural de infraestrutura operacional persistente (Documento 105)

- Freshness Gate CP148 `d92a426fcdecfc3392244f8625631d26486a9c09` consistente; banco factual persistente segue inexistente segundo evidência disponível;
- aprovada condicionalmente arquitetura de referência para piloto: PostgreSQL gerenciado + object storage + executor autenticado, segregados de CI;
- preservados OES-H1/OES-P1, migrações, hashes congelados e semântica não normativa;
- shortlist investigativa Neon, Supabase, AWS RDS; comparação de backup/restore, rede, custos e disponibilidade; fornecedor não escolhido;
- gates ODB-01–ODB-12 definidos; sem gastos, conta, migration, deploy, banco factual ou experimentação;
- B1R1 janela observada aberta às 08:14:15 de Recife, sem live preflight ou ativação; não declarar expiry prematura;
- decisão registrada em `docs/governance/105-gate-arquitetura-banco-operacional-persistente-oes.md`.

## 2026-10-19 — CP149

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP149.md`; pointer e STATE reconciliados para CP149;
- `PERSISTENT_OPERATIONAL_DB_ARCHITECTURE=APPROVED_WITH_CONDITIONS`;
- `OPERATIONAL_DB_READINESS=NOT_READY`, `OPERATIONAL_DEPLOYMENT=NOT_AUTHORIZED`;
- `B1R1_ACTIVATION=NOT_PERFORMED`, Phase 5 not started;
- próxima ação depende de escolha/aprovação específica de fornecedor e orçamento; pausa obrigatória.

## 2026-10-19 — Seleção condicional de solução gratuita para piloto OES (Documento 106)

- user owner explicitou preferência por serviço gratuito; técnica anterior OES-H1/OES-P1 preservada;
- investigação de fontes primárias confirmou Neon Free 1 GB DB (atualizado 02/10/2026), 100 CU-h/mês, seis horas de restore e object storage 5 GB em beta;
- **Neon Free** torna-se candidato prioritário, ainda sem aprovação de cadastro/provisionamento;
- Supabase Free alternativo: 500 MB, pausa por inatividade, sem backups automáticos;
- R2 Standard free-tier alternativo offsite requer billing subscription e pode cobrar excedentes; não aprovado;
- independência de backup `pg_dump` e Artifacts + restore ensaiado é condição eliminatória;
- ODB-01–ODB-12 permanecem exigências; sem produção, credenciais, custo, epoch novo ou source query;
- Documento 106: `docs/governance/106-selecao-condicional-piloto-postgresql-gratuito-oes.md`.

## 2026-10-19 — CP150

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP150.md`; README e STATE reconciliados com CP150;
- `FREE_FIRST_PRIORITY=APPROVED_AS_USER_PREFERENCE`;
- `PREFERRED_CANDIDATE=NEON_FREE`; `PROVIDER_OWNER_APPROVAL=PENDING`;
- `INDEPENDENT_BACKUP=MANDATORY_AND_NOT_CONFIGURED`;
- `OPERATIONAL_DEPLOYMENT=NOT_AUTHORIZED`, `B1R1_ACTIVATION=NOT_PERFORMED`;
- próximo bloco dependente de novo `Prossiga`; pausa obrigatória.

## 2026-10-19 — Diligência e pacote de autorização para sandbox Neon Free (Documento 107)

- Freshness Gate CP150, HEAD `b6fe5a242e2e4c5f5ae1ee52f5478c629416fb8d`, coerente;
- evidência atualizada do Neon: Postgres Free disponível em São Paulo (`aws-sa-east-1`), mas Object Storage integrado indisponível na região; Object Storage atingiu GA em setembro/2026;
- corrigida **prospectivamente** a hipótese "beta" do Documento 106, preservando seu snapshot histórico;
- preparo de instruções para cadastro pelo owner após aprovação expressa, TLS autenticado, isolamento das credenciais, data minimization e read-only smoke test;
- backups independentes continuam não configurados: opção local criptografada sob responsabilidade do operador; serviço externo cobrado não aprovado;
- proposta de autorização sintética sem custos e sem dados clínicos pessoais incluída no `docs/governance/107-pacote-autorizacao-neon-free-sandbox-oes.md`;
- nenhum banco, serviço, migration, conexão factual ou evento criado.

## 2026-10-19 — CP151

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP151.md`, README/STATE atualizados para CP151;
- `NEON_FREE_SANDBOX_AUTHORIZATION_PACKAGE=READY`, `NEON_FREE_SANDBOX=NOT_PROVISIONED`;
- `OPERATIONAL_DB_READINESS=NOT_READY`, `B1R1_ACTIVATION=NOT_PERFORMED`;
- pausa obrigatória até aprovação específica e novo `Prossiga`.

## 2026-10-19 — Decisão owner: Neon Free sandbox sintético / Documento 108

- decisão explícita recebida: `APPROVED — Neon Free sandbox / Documento 107 / OES / synthetic-only / aws-sa-east-1 / no paid services`;
- finalidade restrita: projeto Free na região São Paulo para conectividade e testes sintéticos; proibição de despesa, dados clínicos pessoais e atos científicos factuais;
- interface Neon do ChatGPT permanece não instalada; provisionamento depende de ação do titular;
- criado `docs/governance/108-decisao-owner-sandbox-neon-free-synthetic-oes.md` e SQL de conectividade read-only `database/f4-neon-free-sandbox-connectivity-readonly.sql`, ambos **sem execução**;
- nenhum banco, conta, senha, source query, migration factual ou evento;
- ODB-08 backup/restauração independente continua bloqueante.

## 2026-10-19 — CP152

- criado `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP152.md`, ponteiro e STATE atualizados para CP152;
- `NEON_FREE_OWNER_SCOPE_APPROVAL=APPROVED`; `NEON_FREE_SANDBOX=NOT_PROVISIONED_BY_OES`;
- `NEON_SANDBOX_CONNECTIVITY_TEST=PREPARED_NOT_EXECUTED`; `B1R1_ACTIVATION=NOT_PERFORMED`;
- STOP até confirmação de projeto Neon criado/conexão ao plugin e novo `Prossiga`.

## 2026-10-19 — Primeira conexão do sandbox Neon Free (Documento 109 / CP153)

- leitura factual do projeto Neon confirmou `oes-sandbox`, região São Paulo, PostgreSQL 18.6, branch padrão pronta;
- executor Neon rejeitou múltiplos comandos SQL em prepared statement; consulta SELECT única read-only teve PASS e observou horário de banco `2026-10-19T11:59:14.637Z`;
- role `oes_sandbox_owner` identificado; sem migrations/DDL/queries científicas/mutations;
- dependências ODB-03 e ODB-05–12 ainda não satisfeitas, inclusive backup independente;
- Documento 109: `docs/governance/109-resultado-conectividade-readonly-neon-free-sandbox.md`;
- CP153: `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP153.md`; README/STATE reconciliados, pausa obrigatória.

## 2026-10-19 — Inventário Neon Free e expiração factual da janela B1R1 (Documento 110 / CP154)

- via Neon SQL SELECT-only, `oes-sandbox` apresentou `public` sem tabelas/funções OES, extensão `plpgsql`, banco ~7536 kB;
- `oes_sandbox_owner` possui privilégios administrativos; `ssl=off` reportado pelo servidor não verifica TLS de conexão externa;
- tempo factual PostgreSQL `2026-10-19T12:05:22.721Z` e relógio Recife 09:05:48 comprovaram fim da janela 08:00–09:00; B1R1 não foi ativado validamente;
- estado da janela registrado `EXPIRED_NOT_EXECUTED`, sem backdating, reprogramação ou source request;
- Documento 110: `docs/governance/110-inventario-readonly-neon-free-e-expiracao-b1r1.md`; CP154: `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP154.md`;
- preparada estratégia de branch segregada e ledger de migrations, sem criar branch/role/schema;
- backup independente e ODB integral pendentes; pausa obrigatória.

## 2026-10-19 — Plano de migrations Neon sintético (Documento 111 / CP155)

- Freshness Gate confirmou CP154/HEAD `678a0d8fb007b733e7aa2be10db42d5faceafc7f`;
- CI S5 aplicava 36 entradas: `poc-s1.sql` + migrations 002–036, wrappers 031/032/033 e 14 fragmentos relativos `\ir`;
- criado manifesto de ordem `database/f4-neon-sandbox-schema-migration-manifest.txt` e Documento 111 com gate BRG-01–10 para branch isolada, recursos Free, roles, ledger/hashes e provas;
- Neon SELECT-only confirmou zero tabelas e ~7536 kB, sem alterações de schema ou dados;
- nenhuma branch, migration, fixture, owner secret ou taxa criada; B1R1 continua EXPIRED_NOT_EXECUTED;
- checkpoint `archive/handoffs/oes/OES_Continuidade_2026-10-19_CP155.md`, pointer/STATE reconciliados; pausa obrigatória.



## 2026-10-19 — Revisão estática das migrations e preparação de autorização específica Neon (Documento 112 / CP156)

- Freshness Gate CP155/HEAD `097d35b7fc38f81396285798cf314def9bd81aed` confirmou nenhum commit posterior;
- revisados estaticamente no GitHub os 36 SQL entrypoints e 14 arquivos auxiliares da ordem S5, sem execução e sem hashes SHA-256 de checkout;
- identificados `INSERT` estruturais/condicionais em 031a/032a, wrappers transacionais 031–033, ausência de wrapper explícito em 034–036 e DROP/CREATE TRIGGER em 034;
- preparado Documento 112 com F4-NBR-01–05, estados individualizados BRG-01–10, requisitos de privilégio mínimo, TLS, runner `psql`, ledger, falha/reconciliação e Free quotas;
- API Neon de leitura confirmou `oes-sandbox` com única branch default; saldo de quotas/billing efetivo e segurança externa ainda pendentes;
- autorização específica para criar `oes-schema-test` = PREPARED_NOT_APPROVED; migrações exigirão autorização posterior separada;
- nenhum CREATE BRANCH/ROLE/SCHEMA/TABLE, migration, backup, fixture factual, Epoch, B1R1 activation ou custo realizado;
- criado CP156 e reconciliados STATE, CHANGELOG e ponteiro; B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada; pausa obrigatória.


## 2026-10-19 — Pré-gate offline, diligência Free e contrato de ledger (Documento 113 / CP157)

- Freshness Gate CP156/HEAD `cd7855c1fa366716569e35acbd5f81337b866caa` = identical, sem drift;
- criado script `scripts/oes_neon_migration_preflight.py` sem conexão SQL, com pin de HEAD e inventário 36 SQL + 14 fragmentos `\\ir`, verificações estáticas e hashes SHA-256 de bytes em checkout imutável futuro;
- criados sete testes unitários puramente sintéticos; 7/7 OK em ambiente local Python 3.13.5; Git blob dos arquivos publicados coincide com artefatos locais testados;
- CLI sem HEAD bloqueia com exit 2; nenhum ensaio em checkout integral de 50 SQL e nenhum teste CI factual deste script;
- `psql` não disponível no ambiente local; ledger/runner não implementados; contrato lógico e política fail-closed em caso de commit incerto preparados no Documento 113;
- Neon API read-only identificou assinatura `free_v3`, limite account-level de 10 branches, única branch default e limite lógico de 1 GiB; sem extrato de billing/consumo do titular;
- nenhuma operação Neon write, criação de branch/role/schema/ledger, migration, fonte científica factual, novo Epoch ou custo;
- Documento 113 esclarece a notação literal de diretiva `\ir` sem corrigir retroativamente CP156;
- CP157 criado; STATE/CHANGELOG/pointer reconciliados; B1R1 EXPIRED_NOT_EXECUTED, backup independente pendente, Fase 5 não iniciada; pausa obrigatória.


## 2026-10-19 — Workflow offline de inventário e bloqueio PG18 (Documento 114 / CP158)

- Freshness Gate CP157/HEAD `3ecb187d04edc75a9b957bef5c252d746607d76e` = identical;
- novo workflow `.github/workflows/f4-neon-offline-preflight.yml` para checkout imutável, sete testes unitários sintéticos e inventário SHA-256 de 36 entradas e 14 fragmentos, com artifact e sem segredos/SQL;
- repetidos 7/7 testes sintéticos locais OK, mas execução CI do novo workflow e SHA-256 real do inventário não confirmados;
- tentativa de checkout local GitHub bloqueada por DNS; PG17.11 disponível como biblioteca de desenvolvimento, sem cliente `psql` ou servidor PostgreSQL 18 validado; ledger/runner não executados;
- Documento 114 e CP158 registrados; BRG-04 permanece pendente de prova CI, BRG-05/06/07 pendentes;
- nenhuma branch `oes-schema-test`, schema, role, ledger, migration, custo ou operação factual Neon; B1R1 EXPIRED_NOT_EXECUTED, Fase 5 not started; pausa obrigatória.


## 2026-10-19 — Tentativa de verificação da CI sem run recuperável (Documento 115 / CP159)

- Freshness Gate CP158/HEAD `94175cafebd9d960d4cb5341090f02cff4ae146e` = identical;
- workflow de inventário offline permanece publicado, sem evidência verificável de run, conclusão, logs ou artifact na integração atual;
- identificador de execução GitHub Actions indisponível; consulta pública não acessível no ambiente; **não se declara sucesso ou inexistência da execução**;
- Documento 115 e CP159 registrados; SHA-256 canônico de 50 SQL e ensaio PostgreSQL 18/ledger continuam pendentes;
- nenhuma branch, role, schema, migration, custo ou trabalho factual Neon; B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada; pausa obrigatória.

## 2026-10-19 — Evidência positiva de inventário offline na CI (Documento 116 / CP160)

- Run GitHub Actions `39256905894`, job `118074372781`, `completed/success`; 7 testes unitários sintéticos OK;
- commit fixado `55ef8051054652b3823de743293524f317a33ec6`, 36 migrations e 14 fragmentos verificados;
- artifact `12186719617` recuperado, `inventory.json` SHA-256 `5694be45dd10c39131e6a74270bbf66cbb30ee21aba7bd47c91e96d2f2ea2504`, digest agregado `228583f1cffc9774829b94eb0747537a3939ecf5334034f66bca990576c11ae6`;
- BRG-04 aprovado estritamente para prova estática no commit testado; nenhum SQL executado nem Neon acessado pelo workflow;
- PostgreSQL 18/psql, ledger, restore, privilégio e autorização de branch permanecem pendentes; B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada;
- Documento 116 e CP160 registrados; pausa obrigatória.


## 2026-10-19 — Ensaio PG18 sintético preparado, não executado (Documento 117 / CP161)

- Freshness Gate CP160/HEAD `255663e154067ecca3f5073ec96ad69d084f4e6b` = identical;
- publicado novo workflow manual `.github/workflows/f4-neon-pg18-schema-rehearsal.yml` usando PostgreSQL 18 descartável, 36 migrations na ordem do manifesto, 14 includes indiretos, sem fixtures, sem acesso Neon;
- script faz inventário fixado e SHA-256, executa psql com stop-on-error e coleta logs, versão PG18 e contagens estruturais;
- não houve execução de run/job/artifact e portanto não há PASS PG18, ledger nem comprovação BRG-05/06/07;
- Documento 117/CP161 registrados; B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada, backup independente pendente; pausa obrigatória.


## 2026-10-19 — CI sintética PG18 acionável por push (Documento 118 / CP162)

- Aprovação específica do owner para CI sintética, não Neon;
- workflow PG18 atualizado para push em main apenas quando o próprio arquivo muda, mantendo workflow_dispatch;
- commit `0f56b7f69bc5e3abba0fdb235d88cd3ac1e619e5`;
- não foi possível verificar run, logs ou artifact após o commit; PASS PG18 pendente;
- CP162 criado, sem mutações Neon; B1R1 expirado, Fase 5 não iniciada.


## 2026-10-19 — Ensaio PG18 sintético concluído 36/36 (Documento 119 / CP163)

- Descoberta da lista GitHub Actions via `mcp__GitHub__fetch` em `/actions/runs` sem query, run `39261597847` gerado por push no commit `0f56b7f69bc5e3abba0fdb235d88cd3ac1e619e5`;
- job `118090362879` success, PostgreSQL 18.6/psql 16.15, 36 migrations aplicadas em PG18 descartável, 14 includes; artifact `12190502582`, 2 epochs estruturais e digest `228583f1cffc9774829b94eb0747537a3939ecf5334034f66bca990576c11ae6`;
- BRG-05 PG18 schema sequential install verificado somente no commit testado; ledger e recuperação ainda não ensaiados, Neon não alterado;
- Documento 119, CP163 e pausa obrigatória; B1R1 EXPIRED_NOT_EXECUTED, Fase 5 não iniciada.


## 2026-10-19 — Falhas de ledger e locks em PG18 sintético (Documento 120 / CP164)

- Freshness Gate CP163/HEAD `4a2d9d2e60c2b86ca789944dd69a343c8fb4ee01` = identical;
- criados bootstrap SQL sintético de eventos append-only, harness de falhas e workflow PG18 local/CI limitado por destino e escopo;
- run Actions `39263916981`, job `118098438290`, PG18.6/psql 16.15: 17/17 verificações sintéticas de atomicidade da transação, rollback, intenção durável, replay, drift, commit-gap e advisory lock PASS;
- artifact `12191953694` recuperado, digest ZIP `6eefdb6ed5986330b05cc03cda2e53abff8a3ca46a17fea12fbe475ddc81622f`, HEAD do teste `2acabe21102774bae5ce86d15858dc434e905bf5`;
- Documento 120 descreve caminhos candidatos transacional e commit legado com falha incerta: **nenhum runner com lock contínuo, reconciliação ou ledger real foi implementado**;
- Neon intocado, backup independente pendente, B1R1 expirado sem execução e Fase 5 não iniciada; CP164 e pausa obrigatória.


## 2026-10-19 — Guardião persistente PG18 e contraprova de commit após crash (Documento 121 / CP165)

- Freshness Gate CP164 HEAD `2ad4da0fbd725273ed253d88fd3ccc29ed2a2ff8` = identical;
- publicados script sintético de guardião `scripts/oes_pg18_guardian_synthetic_test.py` e workflow PG18 `.github/workflows/f4-pg18-guardian-synthetic.yml`, sem mutações Neon;
- runs `39266423818` e `39266711331` FAILED, por lock retido durante `pg_sleep` ativo após SIGKILL e newline incorreto na versão intermediária; falhas preservadas;
- run `39266780706` SUCCESS no commit `064d970ddbc1e4a4830a44472074eaec5734698b`, 15/15 controles PASS, servidor PostgreSQL 18.6, psql 16.15, artifact `12193207877`, ZIP SHA-256 `867f2189872cbdd3accf12851f6d4d1843a63bbea7b1a5bf4e7f7c62a39f6175`;
- contraprova: SQL em voo pode fazer commit após perda do guardião, exigindo intenção durável, supervisor, bloqueio de replay e reconciliação pós-condição; lock isolado insuficiente;
- Documento 121 e CP165; BRG-06/07 modelados/testados sinteticamente, ledger operacional e safety runner NÃO liberados; B1R1 expirado, Fase 5 não iniciada; pausa obrigatória.


## 2026-10-19 — Novo ensaio de supervisor PG18 preparado, CI na fila (Documento 122 / CP166)

- Freshness Gate CP165 HEAD `2ebd3a56da271a4d98859d6b0e5c9db5c40a8ea3` = identical;
- criados catálogo de pós-condições sintéticas, harness Python de reivindicação concorrente de intent `prepared` via índice único, cancelamento sob perda do guardião e reconciliação conservadora; workflow PG18 descartável acionado por push específico;
- run `39278420804` no SHA `7bba5cbd3a5c1cf9d628049b2b00643f8d21b226` e job `118148257964` ainda `queued` nas verificações; nenhum PASS/FAIL técnico do harness, log/artifact ou versão PG18 de execução confirmados;
- Documento 122 e CP166 documentam limites e estado pendente; nenhuma alteração Neon, B1R1 expirado e Fase 5 não iniciada; pausa obrigatória até novo `Prossiga`.


## 2026-10-19 — Prova sintética supervisor PG18 recuperada (Documento 123 / CP167)

- Freshness Gate CP166/HEAD `ab9e7ff7ab64ab8125e073f3f5764ab5257526d6` = identical;
- run `39278420804`, job `118148257964` e commit testado `7bba5cbd3a5c1cf9d628049b2b00643f8d21b226`; logs/artifact `12199766445` demonstram **25/25 PASS** no harness, PG18.6/psql16.15;
- SHA ZIP `57dc8e2ba0af83bbfb352735989e48e965cdeafc7111e0725c5a795abadfea9e` verificado, reivindicação concorrente tem um único vencedor, supervisor bloqueou novo SQL após crash e preservou `uncertain` sem applied/retry automáticos;
- metadados REST de run/job evoluíram de `queued` para `in_progress` com `conclusion=null` na última verificação, apesar de logs/artifact; não declarar job administrativamente concluído;
- Documento 123 e CP167; provas exclusivamente sintéticas, sem runner operacional ou Neon writes; B1R1 expirado sem execução e Fase 5 não iniciada; pausa obrigatória.


## 2026-10-19 — Política proposta de exclusividade e catálogo não revisado de 36 migrations (Doc 124 / CP168)

- Freshness Gate CP167/HEAD `0d884ab84e449398ec0367a08364cfde1e5cb8f8` = identical. Run CI supervisor `39278420804` e job `118148257964` confirmados `completed/success` em nova leitura;
- Documento 124 propõe protocolo fail-closed de intent/claim, lock cooperativo, supervisão e pós-condições, explicitando que **não há fencing efetivo nem runner operacional**;
- `database/f4-reconciliation-postconditions-draft.json` cobre 36 caminhos em ordem do manifesto, **0/36 revisados**, zero pós-condições, flags replay/execute/reconcile todas falsas;
- linter Python offline, 11 testes negativos/sintéticos e workflow read-only de catálogo criados;
- CI `39282514522`, SHA `52f796f3b500e550335c06a33c761369804fd3e6`: 11 testes OK e artifact `12201766282` íntegro (SHA ZIP `208b607dfd72d6ddde9710cef0da0fea093e562fd92a2e76d3e82a3e0f832e8b`); status run/job administrativo ainda não confirmado (`queued/conclusion=null`);
- Documento 124, CP168 e continuidade; nenhuma escrita Neon; B1R1 EXPIRED_NOT_EXECUTED; Fase 5 não iniciada. STOP.


## 2026-10-19 — Auditoria de fontes para candidatos 031–036 (Documento 125 / CP169)

- Freshness Gate CP168 `d213a618ce6fa87c8008c8e5da30a3ff219048fa` idêntico ao main; CI anterior do catálogo `39282514522` agora completed/success;
- candidatos documentados separadamente para 031–036, com identificação de seeds e grandfathering 032, triggers com DROP/CREATE em 034/036, dupla substituição de funções 035, e fronteiras dos wrappers 031/032/033;
- verificador somente leitura e oito testes sintéticos publicados; CI `39297500185`, job `118213715729`, completed/success no SHA `feb2b9f115e94a09c975b98f61d7a5ffda53438d`, 8/8 OK;
- artifact `12209110983` SHA ZIP `ff1c7b237c5b5c1246b60bdb2f3cae19073acb88e5b793b254559169873551f1`; 6 entrypoints, 14 fragmentos e zero pós-condições validadas;
- Documento 125, CP169; catálogo principal permanece 36 UNREVIEWED, sem replay, sem execução ou reconciliação automática. Neon intocado; B1R1 expirado e Fase 5 não iniciada; pausa obrigatória.


## 2026-10-19 — Fotografia estrutural e falhas induzidas em PG18 031–036 (Documento 126 / CP170)

- Freshness Gate CP169/head `f928807e76b74dc32b65fe3a707c72232c721c55` = identical;
- script e workflow PG18 descartável criados para baseline 001–030, snapshots pré/pós 031–036 e injeções de falha sem acesso Neon;
- primeira CI `39349451906` FAILED no comparador (tentativa de consultar `contract_epoch` antes da migração 031); corrigida com consulta condicional, sem ocultar falha;
- segunda CI `39349564581`, commit `46af0a575e30d640dedd97edf84315ebc5f6f310`, job `118390284507`, completed/success, **29/29 PASS**; artifact `12233090040`, SHA-256 ZIP `6aea06318fb097c66066a75e13b8e03ae23ff52c6c7cf07a9bfffb9009431a3e`;
- rollback estrutural do wrapper 031/032/033 antes do COMMIT, remoção persistente de trigger sob replay negativo interrompido em 034/036, definição parcial da primeira função em 035;
- Documento 126 e CP170; zero pós-condições aprovadas e grandfathering populado 032 ainda sem teste; proibição de reexecução automática e escrita Neon mantida; B1R1 expirado e Fase 5 não iniciada; pausa obrigatória.


## 2026-10-19 — Grandfathering 032 com registros preexistentes em PG18 sintético (Documento 127 / CP171)

- Freshness Gate CP170/head `238b2a11cf26c94958e075ad852575419958b38e` = identical;
- publicados fixture constraint-consistente, harness CI-only e workflow `f4-pg18-032-grandfather-synthetic.yml` sem acesso Neon;
- run `39350571819`, job `118393517271`, completed/success, SHA `a060f7055063bf83ce8e880193b08f9c941e46f3`, PostgreSQL 18.6, **19/19 PASS**; artifact `12233056788` ZIP SHA-256 `4191c4936b523b7ea9e2d7e176a14770b5daa6eb618dd6832a23f340b899b339`;
- as 3 entradas de origem foram preservadas e grandfathered na instalação regular, revertidas antes do COMMIT induzido mantendo fontes, e não registradas quando marker de contrato era artificialmente preexistente;
- Documento 127/CP171; 36 migrations UNREVIEWED e zero pós-condições operacionais aprovadas, nenhum replay/ledger/runner operacional e nenhuma alteração Neon. B1R1 expirado e Fase 5 não iniciada. Pausa obrigatória.


## 2026-10-19 — Ensaio PG18 de comportamento temporal 034–036 (Documento 128 / CP172)

- Freshness Gate CP171/HEAD `e8219a04ab322eb51d401ce37177e5f5e33b1cba` = identical;
- publicados fixture exclusivamente artificial, harness e workflow PG18 para 034 chronology, 035 preflight (FAIL/WAIT/PASS) e 036 first completed event;
- primeiro run `39355352898` FAILED em fixture incompatível de calendário SLA pós-036, sem erro de migration; corrigido na preparação do cenário;
- run `39355448709`, job `118409046787`, completed/success, SHA testado `d0c378a99b36f331bc1f5df627cd024448a421e1`, PostgreSQL 18.6, **30/30 PASS**, artifact `12235255740`, ZIP SHA-256 `a9326e8d6d5aa3a2f282460ed3465be295767f6d2d513c4f2d1986523b8e2442` conferido;
- provas limitadas a dados/autoridade artificiais, não ativação factual, ciência ou pós-condições formais; Documento 128 e CP172, catálogo 36 UNREVIEWED / zero aprovadas, sem operações Neon, B1R1 expirado e Fase 5 não iniciada; STOP.


## 2026-10-19 — Cenários negativos 034–036 e triggers desabilitados no PG18 (Documento 129 / CP173)

- Freshness Gate CP172/main `f2f89ed65eff43ca38b482506c7106048b805aa4` identical, 0 drift;
- CI sintética isolada publicada para autoridade ausente/conflitante, conectividade bloqueada, oportunidades incompletas, desvio posterior e controle negativo administrativo de triggers 034/036;
- run `39356550539`, job `118412553302`, completed/success, SHA testado `b5f0eb3c0b3d95b7e864c3fdbbfb05dfc7baf997`, 27/27 PASS; artifact `12235317764`, ZIP SHA256 `dec06e6b79afe9eb34902e804578eb10aa28fe04d19dab774f4dd6a3ae5fec34`;
- guards de ausência/conflito/fonte bloqueada/oportunidade incompleta recusaram autorizações; desativar triggers 034/036 por superusuário **somente sintético** permitiu bypass e reabilitação não corrigiu registros retroativamente; reforça BRG-03 ainda pendente;
- Documento 129, CP173 e proibição de reconciliação automática mantida: catálogo principal 36 UNREVIEWED e zero condições aprovadas; Neon intocado, B1R1 não executado, Fase 5 não iniciada. STOP.


## 2026-10-19 — Matriz bloqueante de suficiência de evidências 034–036 (Documento 130 / CP174)

- Freshness Gate CP173/main idêntico a `9d39071800343151b917ea7d00862f12f8c00f4a`, modo alto;
- matriz candidata das migrations 034, 035 e 036 com 12 controles cada, **36 requisitos não coletados**, zero validações, sem autorização operacional; inclui integridade dos dados anteriores, privilégios, trilha DDL, ledger, backup/restore e revisão humana;
- linter estático e 12 testes publicados, workflow read-only sem PostgreSQL; run `39357315282`, job `118414984671`, completed/success em `bce4b359c5658ce94342b457cd79b06f3bab6b32`, 12/12 OK;
- artifact `12235633344` SHA ZIP `6db9387eb7b10476d03ba5403f6b145510f4bbda699da8163b9459c8c7959537` íntegro; conteúdo indica nenhum SQL executado ou Neon acessado e zero pós-condições validadas;
- Documento 130/CP174, catálogo principal 36 UNREVIEWED, auto flags false, sem ledger/runner operacional, Neon intacto, B1R1 expirado e Fase 5 não iniciada. STOP.


## 2026-10-19 — PG18 sintético: roles, permissões negativas e auditoria DDL (Documento 131 / CP175)

- Freshness Gate CP174 `8c8a54937f9ef1a697c309d4e7876dd473ff8a8c` idêntico a main;
- harness e CI de PostgreSQL 18 descartável com três roles NOLOGIN de teste, grant explícito, denials de alteração de triggers 034/036 e funções temporais, mais event trigger de auditoria transacional;
- runs `39358068414` e `39358143142` FAILED por asserções de saída booleana no harness; run corrigido `39358223730`, job `118417944949`, completed/success no commit `b53897af4e12052c122f5ab1d1c879f1a32c52d1`, **38/38 PASS**;
- artifact `12236325916` SHA ZIP `44107e32b45fcf7b4698572d736e38005370348d6465d3bd320c2544ec23a408`; duas alterações administrativas de guard 034 foram gravadas no log interno transacional, mas rollback removeu evento não confirmado;
- Documento 131/CP175; DDL audit externo imutável e privilégio mínimo Neon não demonstrados, BRG-03/06/07/08/09 pendentes; catálogo 36 UNREVIEWED/0 aprovado, Neon sem alteração, B1R1 expirado e Fase 5 não iniciada. STOP.


## 2026-10-19 — Modelo-alvo bloqueante de roles e auditoria independente (Documento 132 / CP176)

- Freshness Gate CP175/main idêntico a `0d81a9eff96ba545075c4bfe9c5071414f45510c`;
- documento 132, modelo estruturado de 6 papéis, 12 controles não satisfeitos e 4 alternativas de log; ownership e `SET ROLE` tratados como riscos de elevação não resolvidos, sem falsa garantia por ACL;
- publicado validador offline, 16 testes e workflow GitHub Actions estático sem banco; run `39361692980`, job `118429107779`, completed/success no commit `fd75b3a41a1cdf9fe23ec1cb2626bb349efdd431`, **16/16 PASS**;
- artifact `12236864111`, SHA ZIP `d91577ca76868f4612eda88a5a6cb7c9083d243f12afd5574b1490133a8e902c` íntegro; nenhum SQL, Neon, serviço pago ou auditoria externa configurada;
- não assumir que exportação Neon de logs seja gratuita; consulta Free/custos e autorização do titular ainda pendentes. Catálogo 36 UNREVIEWED, 0 pós-condições aprovadas, matriz 034–036 36 NOT_COLLECTED; BRG-03/06/07/08/09 pendentes;
- Documento 132 / CP176, B1R1 expirado e Fase 5 não iniciada; pausa obrigatória.


## 2026-10-20 — PG18: LOGIN, SET/INHERIT e recibos de auditoria simulados (Documento 133 / CP177)

- Freshness Gate CP176/head `1bed3de41ebc9dd5a670e867d38bc3c2e6825669` identical, modo alto;
- script e workflow de CI descartável para três credenciais LOGIN artificiais, role owner NOLOGIN, negativas `SET ROLE`/`INHERIT` e demonstração de DDL via elevação temporária sobre trigger 034;
- primeiro run `39404590522` FAILED por role proprietária sem USAGE no schema; run corrigido `39404695131`, job `118567684999`, completed/success em `39ad812f55fd7b79c70f80766f0a85c3e9ea713c`, **41/41 PASS**;
- artifact `12256624023` SHA ZIP `e40f13a2254d9e8d41e14b87b3c758f6e2f1a0200e1f35a3d96d6aee240c014f`; 8 recibos em filesystem CI mantidos após SQL rollback, cinco cenários de lacuna/corrupção detectados; **não é audit externo independente/imutável**;
- Documento 133/CP177; BRG-03/06/07/08/09 continuam sem autorização operacional; catálogo principal 36 UNREVIEWED e 0 pós-condições aprovadas; nenhum Neon nem serviço pago; B1R1 expirado, Fase 5 não iniciada. STOP.


## 2026-10-20 — Cadeias transitivas de privilégio e limites dos recibos (Documento 134 / CP178)

- Freshness Gate CP177/main identical em 73280fd0fdc7f0dd440feee0f741299d1d34e476; modo alto. Scripts/workflow sintéticos PG18 adicionados, sem Neon.
- Run 39410126403/job 118585562919, commit 909922efd400b237181445c5a206f97b3fcc19e9, completed/success, 40/40 PASS. Artifact 12259205919, ZIP SHA256 4577ddde26943d00c05e7dc9b4143ab288d106aa4692ee5e04a1e641f3be5c46 íntegro.
- ADMIN FALSE negou tentativas de delegação. SET TRUE em cadeia habilitou SET ROLE owner; INHERIT TRUE em cadeia habilitou DDL owner sem SET ROLE, ambos no banco descartável.
- Falha simulada do controlador deixou resultado indeterminado; SQL direto fora do wrapper não gerou recibos; adulteração conjunta de arquivo e âncora passou pelo verificador. Não configura auditoria externa imutável.
- Documento 134/CP178. BRG-03/06/07/08/09 bloqueados, 36 migrations UNREVIEWED/zero pós-condições, 36 requisitos 034–036 NOT_COLLECTED, 12 controles de roles não satisfeitos; sem Neon/custos, B1R1 expirado e Fase 5 não iniciada. STOP.


## 2026-10-20 — Proporcionalidade e sequenciamento científico-funcional (Documento 135 / CP179)

- Freshness Gate CP178/main `e78821cc4f377bb51b8640fda7d9c1cd9b538585`: identical, ahead/behind=0; modo alto; sem operações técnicas.
- Documento 135: D0 (desenho/testes descartáveis) prioritário para suficiência científica/funcional; D1 (piloto persistente) e D2 (operação real) não autorizados, sem relaxamento de gates. Novas provas PG18 dependem de hipótese nova e decisão concreta.
- BRG-03/06/07/08/09 bloqueados; BRG-04/05 evidências históricas. 36 migrations UNREVIEWED, zero pós-condições aprovadas, 36 requisitos 034–036 NOT_COLLECTED, 12 controles de roles não satisfeitos.
- Nenhuma CI nova, nenhum Neon/SQL/branch/migration, nenhum serviço pago; B1R1 expirado e Fase 5 não iniciada. CP179 e documento 135; STOP.


## 2026-10-20 — Inventário científico-funcional de prontidão da Fase 4 (Documento 136 / CP180)

- Freshness Gate CP179/main `cabd12b4ede5a82bcb60cfef4054e2ae88dbe38b` identical, ahead/behind=0, modo alto; somente documentação.
- Documento 136: matriz SF-01–SF-14, doze casos AT-01–AT-12 candidatos, seis lacunas G1–G6 e critérios propostos para futuro gate exclusivamente documental. Resultado INVENTORY_COMPLETED_WITH_MATERIAL_GAPS; PHASE_4_DOCUMENTAL_CLOSURE = NOT_READY; nenhuma execução de cenário AT declarada.
- Arquitetura/contratos já consolidados e componentes técnicos validados sinteticamente; calibração real N1/N2 insuficiente; provas científicas integradas e revisão humana permanecem por resolver.
- BRG-03/06/07/08/09 bloqueados; BRG-04/05 históricos; 36 migrations UNREVIEWED, 0 pós-condições aprovadas, 36 requisitos 034–036 NOT_COLLECTED, 12 controles de roles insatisfeitos. Sem PostgreSQL/Neon novos, custo, replay, B1R1 ou Fase 5. STOP.


## 2026-10-20 — Confrontação documental adversarial dos 12 cenários F4 (Documento 137 / CP181)

- Freshness Gate CP180/main `98886a7cb2d710c88fba9f58bd2decb054a0aedd` identical, ahead/behind=0, modo alto, sem execução técnica.
- Documento 137: 12 roteiros AT-01–AT-12 especificados; revisão textual encontrou 9 coerências condicionadas e 3 ressalvas AT-05/09/12. **Zero cenários executados end-to-end; nenhum 12/12 PASS empírico**, nenhuma revisão humana especializada simulada.
- G1 apenas parcialmente especificada; G2–G6 não fechadas; PHASE_4_DOCUMENTAL_CLOSURE NOT_READY.
- BRG-03/06/07/08/09 bloqueados, BRG-04/05 históricos; 36 migrations UNREVIEWED, zero pós-condições aprovadas, 36 requisitos 034–036 NOT_COLLECTED, 12 controles de roles pendentes. Nenhum Neon/PG18/CI/serviço pago novo; B1R1 expirado; Fase 5 não iniciada. STOP.


## 2026-10-20 — Runbook de atualização e retenção da frente de medições empíricas (Documento 138 / CP182)

- Freshness Gate CP181/main `148355f845d4c3307738b251924db43cd80c14a1` identical, ahead/behind=0; modo alto, checkpoint documental.
- Documento 138: R0–R8, matriz AT-01–AT-12 e modelo de ficha de evidência; todos os 12 cenários descritos, **zero execuções** ou julgamentos científicos independentes atribuídos.
- Frente estratégica PubMed e ClinicalTrials.gov explicitamente preservada com PILOT-01–09, E0–E5 e readout dos Docs 91/94/95/104/110: B1R1 expirado sem execução, sandbox Neon Free testado apenas em leitura, novo epoch e coletas não autorizados. Próxima etapa candidata é decisão documental de prontidão mínima D1/ODB sem Neon SQL.
- PHASE_4_DOCUMENTAL_CLOSURE NOT_READY; BRG-03/06/07/08/09 bloqueados e BRG-04/05 históricos; 36 migrations UNREVIEWED, zero pós-condições aprovadas, 36 requisitos 034–036 NOT_COLLECTED, 12 controles de roles não satisfeitos. Sem SQL/branch/Neon/CI/custos, M3 bloqueado e Fase 5 não iniciada. STOP.


## 2026-10-20 — Matriz de prontidão mínima do piloto PubMed/ClinicalTrials (Documento 139 / CP183)

- Modo médio; Freshness Gate CP182/main `9e762b1edfd96262b9782d9fe87c1a508da46051` identical, ahead/behind 0, checkpoint exclusivamente documental.
- Documento 139 distingue P-A interface não persistente de P-B factual persistente (objetivo estratégico ainda bloqueado); mapeia ODB-01–12 e trilha de decisão/prova G0–G5; nenhuma autoridade adicional concedida.
- BRG-03/06/07/08/09 continuam bloqueados, BRG-04/05 históricos; 36 migrations UNREVIEWED, zero pós-condições aprovadas, 36 requisitos 034–036 NOT_COLLECTED e 12 roles pendentes. B1R1 expirado, Neon sandbox SELECT histórico somente. Sem SQL/Neon/CI/queries/custos. M3 bloqueado; Fase 4 não encerrada, Fase 5 não iniciada. STOP.


## 2026-10-20 — Pacote de decisão owner G0 para o novo piloto factual (Documento 140 / CP184)

- Freshness Gate CP183/main `dba90c228bc2920f35ef687af368e0bd9a43beda` identical, ahead/behind 0. Modo médio; somente documentação e continuidade.
- Documento 140: dez dimensões de governança, seis decisões G0-D1..D6 **PENDING_OWNER**, sete critérios propostos de saída, e formulário-modelo **não assinado**. P-B piloto PubMed/ClinicalTrials.gov priorizado no planejamento, sem aprovação de coleta/epoch/Neon e sem alterar P-A.
- BRG-03/06/07/08/09 bloqueados; BRG-04/05 históricos; 36 migrations UNREVIEWED, 0 pós-condições, 36 evidências 034–036 NOT_COLLECTED, 12 roles pendentes. B1R1 expirado; M3 bloqueado, Fase 4 não encerrada, Fase 5 não iniciada.
- Nenhuma CI/PG18, SQL/Neon/branch/role/migration, query target-specific, serviço pago ou geração de MeasurementEvent. CP185 candidato somente após Prossiga; mudança para alto antes de aprovação substantiva. STOP.


## 2026-10-20 — Ato prioritário proporcional para retomada empírica (Documento 141 / CP185)

- Freshness Gate CP184/main `c657e6ec1f5d2542ed828d35922046cc52b5d9bf` identical, ahead/behind zero, modo médio; sem operação técnica.
- Documento 141: selecionada **conferência futura, manual e read-only, pelo titular, do plano/cotas/risco de cobrança no Neon Free** para endereçar evidência BRG-09. Ato não executado; G0-D1–D6 permanecem PENDING_OWNER. Outras provas custosas/repetitivas foram diferidas sem promover gates.
- BRG-03/06/07/08/09 bloqueados, BRG-04/05 históricos; 36 migrations UNREVIEWED, 0 pós-condições, 36 requisitos 034–036 NOT_COLLECTED e 12 roles pendentes. B1R1 expirado e novo epoch não autorizado; sem Neon/SQL/CI/PG18/source queries/gastos, M3 bloqueado, Fase 4 não encerrada e Fase 5 não iniciada. STOP.


## 2026-10-20 — Verificação read-only parcial do Neon Free (Documento 142 / CP186)

- Freshness Gate CP185/main `8c8eae2f554a1a050bea5d511c89d49dc47d8c6e` identical, ahead/behind 0; modo médio.
- `describe_project` integração Neon read-only: `subscription_type=free_v3`, região aws-sa-east-1, 1 GiB limite lógico por branch, 10 branches limite, contadores de consumo parciais. Nenhuma informação pessoal do owner publicada. Não houve SQL nem mutação.
- BRG-09 e G0-D5 permanecem PENDING_OWNER_FINANCIAL_CONFIRMATION / PENDING_OWNER; dados de cartão, fatura, upgrade e cobrança não disponíveis nesta API. Documento 142 apresenta checklist mínimo sem exposição de informações privadas.
- BRG-03/06/07/08 bloqueados, BRG-04/05 históricos; 36 migrations UNREVIEWED, zero pós-condições, 36 requisitos 034–036 NOT_COLLECTED, 12 roles pendentes. B1R1 expirado; novo epoch não autorizado; sem consultas de fonte/custo; M3 bloqueado, Fase 4 não encerrada, Fase 5 não iniciada. STOP.


## 2026-10-20 — Reconciliação da declaração financeira do titular Neon (Documento 143 / CP187)

- Freshness Gate CP186/main `3c236159ab6ceb0c7c02f48542688b70f39f8be7` identical, ahead/behind 0, modo médio.
- Respostas diretas do titular: Free SIM; upgrades/serviços pagos NÃO; método de pagamento NÃO; avisos cobrança/limites NÃO. Plano `free_v3` confirmado separadamente pela API CP186, demais respostas **somente declaração do titular**. Documento 143 registra evidência sem segredos ou dado pessoal.
- BRG-09 evidência parcial com owner declaration, operacional NOT_APPROVED; G0-D5 informação disponível, aprovação PENDING. Proibido inferir custo zero futuro ou autorização de uso factual.
- BRG-03/06/07/08 bloqueados, 04/05 históricos, 36 migrations UNREVIEWED, zero pós-condições, 36 requisitos 034–036 NOT_COLLECTED, 12 roles pendentes. Sem Neon SQL/mutações, custos, fonte científica, CI/PG18; B1R1 expirado, novo epoch não autorizado, Fase 4 não encerrada e Fase 5 não iniciada. STOP.


## 2026-10-20 — Consolidação de proposta G0 para piloto factual (Documento 144 / CP188)

- Freshness Gate CP187/main `cea01ebe0aa3fb3721369e1aa80d233d01046e03` identical, 0 ahead/behind; modo médio, apenas documental.
- Documento 144 unifica G0-D1–D6: escopo P-B, metadados públicos, backup independente, papéis humanos, custo Free apoiado por API CP186 e declarações CP187, e opção de autorização separada PREPARE_G1_DOCUMENTARY_ONLY. Todas as decisões owner continuam pendentes.
- Sem Neon, SQL, branch, migrations, CI, PG18, source queries ou gastos. BRG-03/06/07/08 bloqueados, BRG-04/05 históricos, BRG-09 não aprovado operacionalmente; 36 migrations UNREVIEWED, zero pós-condições, 36 requisitos NOT_COLLECTED, 12 roles pendentes. B1R1 EXPIRED_NOT_EXECUTED, M3 bloqueado, Fase 4 NOT_READY, Fase 5 NOT_STARTED. STOP.


## 2026-10-20 — Aprovação limitada de preparação G1 documental (Documento 145 / CP189)

- Freshness Gate CP188/main `ee1f7c4c98bbdead73452f093e6d0a924aa64f4b` identical, ahead/behind 0, modo médio.
- Proprietário aprovou expressamente `PREPARE_G1_DOCUMENTARY_ONLY`, zero serviços pagos e **sem** Neon SQL/branch/role/migrations, novo epoch ou consultas de fontes. Documento 145 formaliza seis pacotes G1 e STOP de escopo; não aprova G1 operacional nem decide G0-D1–D5.
- BRG-03/06/07/08 bloqueados, BRG-04/05 históricos, BRG-09 parcial; 36 migrations UNREVIEWED, zero pós-condições, 36 requisitos 034–036 NOT_COLLECTED, 12 roles insatisfeitas. Nenhuma operação Neon/PG18/CI/source, sem gastos; B1R1 expirado, M3 bloqueado, Fase 4 NOT_READY e Fase 5 NOT_STARTED. STOP.


## 2026-10-20 — Inventário documental das migrations do piloto (Documento 146 / CP190)

- Freshness Gate CP189/main `8a799c86caf900bcf9d149620ee19d91de97c37e` identical, 0 ahead/behind, modo médio e G1 exclusivamente documental.
- Documento 146: 36 entrypoints canônicos confrontados com 36 entradas UNREVIEWED do catálogo; wrappers 031/032/033 têm 14 arquivos subordinados `\\ir` e camada temporal 033–036 tem requisitos próprios. Nenhum subset aprovado, nenhuma migration ou CI executada.
- BRG-03/06/07/08 bloqueados, BRG-04/05 históricos, BRG-09 parcial; 0 pós-condições, 36 requisitos 034–036 NOT_COLLECTED e 12 roles pendentes. Sem Neon, SQL, queries PubMed/ClinicalTrials ou gasto; B1R1 expirado, M3 bloqueado, Fase 4 NOT_READY e Fase 5 NOT_STARTED. STOP.


## 2026-10-20 — Closure de wrappers G1-MIG e dependências temporais (Documento 147 / CP191)

- Freshness Gate CP190/main `53cbd7dad1d21594fe66ba60b589f421d4179de9` identical, ahead/behind 0, modo médio.
- Documento 147 inspeciona 031a–e, 032a–d, 033a–e e 034–036: inclusão `\\ir`, objetos cross-schema, guards, chronology, read-only preflight e primeira medição; closure plena 001–030 pendente. Sem replay, SQL, CI/PG18, Neon ou consulta PubMed/ClinicalTrials.
- 36 migrations UNREVIEWED, 0 pós-condições, 36 requisitos 034–036 NOT_COLLECTED, 12 roles não satisfeitas; BRG-03/06/07/08 bloqueados, 04/05 históricos, 09 parcial. B1R1 expirado, M3 bloqueado, Fase 4 NOT_READY, Fase 5 NOT_STARTED. STOP.


## 2026-10-20 — Mapa parcial das dependências 031–036 para 001–030 (Documento 148 / CP192)

- Freshness Gate CP191/main `9904f4af48dafbc53441c005b4c7531f3ce5e449` identical, ahead/behind 0, modo médio e exclusivamente estático.
- Documento 148 confirma produtores `poc-s1`, `002`, `027`, `029`, `030` para objetos de 031–036; varredura 003–026/028 não feita por limite da integração; instalação reduzida segue UNDETERMINED. Sem promoção do catálogo, testes ou SQL.
- BRG-03/06/07/08 bloqueados, 04/05 históricos, 09 parcial; 36 migrations UNREVIEWED, 0 pós-condições, 36 requisitos NOT_COLLECTED, 12 roles pendentes. Sem Neon/PG18/CI/source requests/custo, B1R1 expirado, M3 BLOCKED, Fase 4 não encerrada e Fase 5 não iniciada. STOP.


## 2026-10-20 — Produtores monitor/update 021–028 (Documento 149 / CP193)

- Freshness Gate CP192/main `a7ef8c1a2ae1cde8a3280b302850b34ae0471c17` identical, 0 ahead/behind, modo médio, leitura estática de 021–028.
- Confirmados `maintenance.monitor_cycle` criado em 021 e `update_policy`/`update_signal`/`update_decision` em 027. 022–026/028 inspecionados quanto a CREATE TABLE/funções, sem concluir dispensa. Closure total e subset P-B seguem UNDETERMINED.
- 36 migrations UNREVIEWED, zero pós-condições aprovadas, 36 requisitos 034–036 NOT_COLLECTED, 12 roles pendentes; BRG-03/06/07/08 bloqueados, 04/05 históricos, 09 parcial. Sem Neon, SQL, CI/PG18, fontes reais ou custos; B1R1 expirado, M3 bloqueado, Fase 4 não encerrada, Fase 5 não iniciada. STOP.


## 2026-10-20 — Mudança aprovada do protocolo de continuidade (CP194)

- Proprietário autorizou regra equilibrada em que cada `Prossiga` cobre uma atividade interna, com relatório de progresso e persistência GitHub normalmente após 3–5 atividades ou antecipada por risco/decisão/retomada. Freshness Gate na abertura do bloco e antes do commit; STATE/CHANGELOG atualizados por relevância, não automaticamente em toda atividade. Formalizado no template canônico e handoff CP194.
- Não foram autorizadas nem realizadas alterações Neon, SQL, CI/PG18, novos epochs, coleta PubMed/ClinicalTrials ou custos; estado científico/operacional da Fase 4 permanece inalterado. STOP.


## 2026-10-20 — Consolidação técnica G1-MIG A1–A4 (Documento 150 / CP195)

- Protocolo equilibrado aplicado: quatro atividades internas consolidadas em uma publicação. Verificadas FKs de 031/032, relações com 021–028, comparação de instalação integral versus reduzida. Proposta `FULL_MANIFEST_36` apenas como baseline documental; nenhum gate de execução aprovado.
- 36 migrations UNREVIEWED, 0 pós-condições, 36 requisitos 034–036 NOT_COLLECTED, 12 roles insatisfeitos; BRG-03/06/07/08 bloqueados, 04/05 históricos, 09 parcial. Sem Neon, SQL, CI/PG18, novos epochs, PubMed/ClinicalTrials ou gasto. STOP.


## 2026-10-20 — Consolidação BRG-06 A1–A4 (Documento 151 / CP196)

- Verificado `set -euo pipefail` com `psql -v ON_ERROR_STOP=1 ... | tee` no passo das 36 migrations em validate-s5. Corrigida dúvida sobre mascaramento estático por tee; nenhum ensaio de falha, rollback ou ledger executado.
- 36 migrations UNREVIEWED, zero pós-condições, 36 requisitos 034–036 NOT_COLLECTED e 12 roles insatisfeitas. Gates e proibições inalterados; nenhuma operação Neon/SQL/CI, source query ou custo. STOP.


## 2026-10-20 — Matriz documental de pós-condições 031 (Documento 152 / CP197)

- Quatro atividades internas A1–A4 consolidadas: objetos da migração 031 e efeitos sobre update_signal_source; 15 tabelas, 22 funções definidas e 26 triggers esperados, incluindo nove dinâmicos. Pós-condições permanecem propostas sem validação PostgreSQL.
- BRG-06 e demais bloqueios mantidos; 36 UNREVIEWED e zero pós-condições aprovadas. Nenhuma execução SQL, Neon, CI ou operação factual. STOP.


## 2026-10-20 — Matriz documental de pós-condições 032 (Documento 153 / CP198)

- Quatro atividades internas A1–A4 consolidadas: 10 tabelas, 56 funções definidas, 23 triggers (quatro diferíveis) e sete colunas em cinco tabelas anteriores. Catálogo de reconciliação não alterado; nenhum gate aprovado.
- BRG-06 e demais bloqueios preservados. Nenhum SQL, CI, operação Neon, consulta factual ou custo. STOP.


## 2026-10-20 — Matriz documental de pós-condições 033 (Documento 154 / CP199)

- Quatro atividades internas consolidadas: 12 tabelas, 27 funções, 23 triggers e 2 views; regras de lifecycle e eventos formuladas em cenários de teste futuro. Não houve validação SQL nem aprovação de pós-condições.
- BRG-06 e demais controles seguem bloqueados. Nenhuma operação Neon/CI/SQL, fonte factual ou gasto. STOP.


## 2026-10-20 — Matriz documental de pós-condições 034–036 (Documento 155 / CP200)

- Quatro atividades internas consolidadas: cronologia e autoridade no início do epoch (034), preflight apenas consultivo (035), semântica da primeira conclusão por fonte e risco concorrente não validado (036). Nenhuma execução PostgreSQL, CI ou aprovação do BRG-06.
- 36 migrações UNREVIEWED, zero pós-condições aprovadas; demais bloqueios preservados. STOP.


## 2026-10-20 — Plano transversal BRG-06 (Documento 156 / CP201)

- Quatro atividades A1–A4 consolidadas: classificação de lacunas 031–036, evidências candidatas G1-E01–E06, aceitação e planejamento de reconciliação. Nenhum SQL/Neon/CI, dados científicos ou aprovação de gate; todos os bloqueios mantidos. STOP.


## 2026-10-20 — Rastreabilidade G1-MIG 031–036 (Documento 157 / CP202)

- Consolidação A1–A4 de 46 IDs originais e 12 detalhamentos candidatos; corrigida contagem preliminar de 11. Apenas documento e handoff, sem atualização do catálogo ou aprovação operacional. STOP.


## 2026-10-20 — Cenários de verificação 033–035 (Documento 158 / CP203)

- Consolidados 12 cenários documentais candidatos, incluindo concorrência V033-06 e mudança após preflight V035-03; nenhuma execução SQL/Neon/CI, aprovação de gates ou nova autorização. STOP.


## 2026-10-20 — Checklist de preparação V033-06/V035-03 (Documento 159 / CP204)

- Consolidado o checklist auxiliar AUT-01–AUT-08 e sua subordinação à governança canônica; não constitui autorização nem novo gate. Permanecem bloqueios e ausência de evidência executada. STOP.


## 2026-10-20 — Pacote documental de evidências e oráculos (Documento 160 / CP205)

- Consolidadas oito variantes candidatas C01–C04/T01–T04, registros conceituais de fixtures e critérios auxiliares de classificação, sem qualquer ensaio executado, autorização operacional ou mudança de gate. STOP.


## 2026-10-20 — Alternativas técnicas e contratos C04/T03/T04 (Documento 161 / CP206)

- Registrada comparação documental de alternativas de sincronização, política temporal e integração do preflight, sem seleção, execução ou alteração de gates. STOP.


## 2026-10-20 — Contratos semânticos SEM-01–SEM-06 (Documento 162 / CP207)

- Consolidado quadro documental de decisões futuras, critérios, alternativas e competências de revisão propostas, sem modificar regras, aprovar soluções ou iniciar ensaios. STOP.


## 2026-10-20 — Pacote para revisão independente SEM-01–SEM-06 (Documento 163 / CP208)

- Consolidada preparação documental do encaminhamento, correspondência com a governança e inventário REV-01–REV-09, sem designação de especialistas, pareceres ou autorizações. STOP.


## 2026-10-20 — Revisão estratégica de simplificação (Documento 164 / CP209)

- Registradas alternativas proporcionais D0 documental, D1 sintético e D2 factual, ainda sem adoção canônica; preservados bloqueios, governança e ausência de autorização para execução. STOP.


## 2026-10-20 — Aprovação de prioridade documental D0/D1 (Documento 165 / CP210)

- Proprietário aprovou D0 primeiro e preparação documental D1, com D2 diferido. Sem autorização operacional, alteração de gates ou serviços pagos. STOP.


## 2026-10-20 — Roteiro de demonstração D0 (Documento 166 / CP211)

- Consolidado roteiro documental de cinco quadros com Ficha N2 real A2, Monitor M2 sintético, fontes verificáveis e divulgação expressa de limitações. Nenhuma execução, nova revisão científica, autorização D1 ou mudança de gate. STOP.


## 2026-10-20 — Apresentação editorial D0 (Documento 167 / CP212)

- Consolidada narrativa externa proposta com rastreabilidade interna, qualificações sobre publicação A2/GRADE/estimativa externa e distinção do Monitor sintético; sem envio, avaliação científica ou execução. STOP.


## 2026-10-20 — Apresentação executiva D0 (Documento 168 / CP213)

- Consolidada versão de duas páginas conceituais para apreciação do proprietário e possível interlocução futura com pesquisadores, mantendo ressalvas científicas e operacionais. Nenhum envio externo, revisão científica independente ou execução. STOP.


## 2026-10-21 — Repriorização D1 e arquitetura evolutiva (Governança 169 / CP214)

- Nova sequência prospectiva registrada: D0 documental/editorial concluído; D1 protótipo sintético funcional como prioridade; D2 factual depois; governança operacional completa posteriormente. Preservado o Documento 165 como registro histórico do escopo documental original.
- Proprietário explicitou preferência por execução em nuvem e softwares gratuitos, sem serviços pagos. Análise crítica identificou indício de acoplamento entre regras de processo e funções SQL, sem declarar causalidade provada.
- Python/monólito modular, FastAPI candidato e PostgreSQL como persistência preferencial permanecem **alternativas em estudo**, não stack de produção homologada nem ordem de implantação. D1-A3 avaliará contratos legados e menores dependências, após `Prossiga`.
- Nenhuma operação SQL/Neon/CI, consulta factual, provisionamento, serviço pago, execução de protótipo ou alteração de gate; 36 migrations UNREVIEWED, zero pós-condições aprovadas, 36 requisitos NOT_COLLECTED, 12 controles de papéis pendentes e demais bloqueios mantidos. STOP.


## 2026-10-21 — D1-A3–A5: especificação funcional e compatibilidade (Governança 170 / CP215)

- Consolidada revisão estática de migrations 021–023, fixture M2, renderer, validador e run histórico S5; não houve reexecução SQL nem inspeção do ZIP do artefato 11455658237 (expiração prevista 2026-11-06).
- Identificadas diferenças de enumeração entre contratos SQL e mapa editorial: tipos de candidatos, dimensões de impacto e códigos de decisão; exigido mapeamento testado sem alterar os códigos canônicos. Fixture com IA/owner sintéticos não comprova revisões efetivas.
- Definido **como proposta** o contrato demonstrativo `oes.d1.monitor_snapshot/0.1` e uma sequência T1 Python sintético/testes isolados → T2 PostgreSQL isolado → T3 nuvem gratuita → T4 conformidade canônica. Nenhuma etapa operacional aprovada, realizada ou financiada.
- Critérios S1–S6 traduzidos em ensaios futuros; documento de solicitação T1 preparado, aguardando aprovação expressa. D1 prioritário; D0 encerrado documentalmente; D2 e governança completa diferidos; bloqueios e gates preservados. STOP.


## 2026-10-21 — CP216: avanço sintético D1-T1 e cobertura S1–S6

- Reconhecida a autorização expressa do proprietário para T1: núcleo Python e testes locais, em memória, apresentação demonstrativa e versionamento, sem SQL/Neon/CI/nuvem/serviços pagos/consultas factuais/migrations/gates.
- Registrados incrementos versionados em `prototypes/d1/`, com cenário M2, sinais, avaliações, decisões explícitas, impacto múltiplo, idempotência, log/replay e controles adicionais de integridade/proveniência; último HEAD pré-checkpoint `c4c1e4aaaa2b00d3394e98f0e66148e891a93d1d`.
- Os 13 testes PASS referem-se à execução local histórica, sem novo reteste durante o CP216. Documento 171 identifica S1–S6 como **PARCIAIS**, riscos e condições necessárias para fechar T1; não há homologação ou equivalência da View SQL canônica.
- T1 permanece aberto; T2/T3/D2 não autorizados. Governança e bloqueios históricos preservados. STOP.

## 2026-10-21 — CP217: consolidação do avanço T1 e estratégia vigente

- Ratificada a sequência oficial D0 documental concluído → D1 sintético funcional → D2 factual condicionado → governança operacional completa posterior. Documentos 169–171 e autorização T1 preservados; T2/T3 não autorizados.
- Consolidado inventário versionado `prototypes/d1/`, HEAD pré-CP217 `bbd0d61d7270cf139c1a895503fc29dd0ec043ab`, e resultados históricos de testes locais 18→21→26→32 PASS; nenhum teste reexecutado nesta consolidação.
- Documento 172 registra matriz S1–S6 PARCIAL, ausência de baseline inicial no demonstrador, README ainda descrevendo 21 testes, rastreabilidade a consolidar e critérios de encerramento T1 pendentes.
- Sem SQL, Neon, CI remota, nuvem, serviços pagos, consultas factuais, alteração de migrations/gates ou encerramento de T1. STOP.

## 2026-10-21 — CP218: aprovação explícita de encerramento técnico restrito D1-T1

- Proprietário aprovou `OES / D1-T1 / SYNTHETIC_LOCAL_TECHNICAL_CLOSURE`: T1 concluído somente como núcleo Python sintético local, com 36 testes PASS e rastreabilidade S1–S6; Documento 173 reproduz decisão e limitações.
- Fonte: `prototypes/d1/`, base executada `768e2190ecde8a8713b80fd2bb378449f2d49033`, documentação consolidada no HEAD pré-CP218 `908e3f65b4507ec2cb74b428b9d381c80d864e92`. Esta atividade foi somente documental, sem reteste.
- T2 permanece não autorizado; nenhuma SQL, Neon, CI, nuvem, dado factual, serviço pago ou alteração de gates. D1 atual, D0 documental fechado, D2 e governança operacional completa posteriores. STOP.

## 2026-10-21 — CP219: autorização restrita de T2-A1

- Proprietário aprovou `OES / D1-T2-A1 / PYTHON_IN_MEMORY_REPOSITORY_BOUNDARY_ONLY`, formalizado no Documento 192. T2-A1 autoriza interface Python de repositório/Unit of Work **exclusivamente em memória**, com testes locais, diretório separado, preservação do T1 (36 testes) e versionamento GitHub com Freshness Gate.
- Continuam excluídos SQL, PostgreSQL, Neon, drivers, CI remota, cloud, API pública, dados reais/factuais, serviços pagos, migrations, gates e T2-A2. T1 continua fechado tecnicamente e D1 é prioridade atual.
- A presente atividade só formalizou a decisão: **nenhum código, teste ou serviço foi executado**. Primeiro incremento T2-A1 condicionado a novo `Prossiga`. STOP.

## 2026-10-21 — CP220: revisão técnica T2-A1

- Documento 193: cinco comandos integrados, 63 testes locais PASS históricos, riscos de replay, atomicidade e documentação ainda abertos.
- T2-A1 permanece em desenvolvimento, T2-A2 não autorizado; sem serviços externos, SQL, Neon ou alteração de gates. Nenhum teste reexecutado nesta atividade documental. STOP.

## 2026-10-21 — CP221: encerramento técnico restrito de T2-A1

- Proprietário aprovou `OES / D1-T2-A1 / SYNTHETIC_IN_MEMORY_TECHNICAL_CLOSURE`; Documento 196 registra encerramento técnico somente da fronteira Python em memória, com cinco comandos e 75 testes locais históricos PASS (39 T2-A1 + 36 T1).
- T1, semânticas históricas, restrições S1–S6, gates e bloqueios científicos inalterados. Nenhum teste foi reexecutado na ativação do checkpoint.
- T2-A2, PostgreSQL, SQL, Neon, drivers, CI remota, nuvem, implantação, API pública, dados factuais e serviços pagos não autorizados. Retomada apenas documental. STOP.


## 2026-10-21 — CP222: proposta técnica documental T2-A2 (Documento 197)

- Consolidadas A1–A3: proposta PostgreSQL local sintética mínima, revisão adversarial F01–F05 e especificação candidata com requisitos E01–E12, testes futuros, preflight e STOP conditions.
- **T2-A2 NOT_AUTHORIZED**; nenhum código/teste/SQL/PostgreSQL/Neon/driver/CI/cloud/fonte factual ou gasto executado. T1 (36) e T2-A1 (75) PASS apenas históricos, sem reteste; semânticas, gates e bloqueios preservados.
- Após novo `Prossiga`: revisão documental final e preparação de pacote de decisão, sem implementação. STOP.


## 2026-10-21 — CP223: preparação documental P2-C1 de T2-A2 (Documento 198)

- Consolidados P1 (autorizado apenas para leitura), P2-A (autorizado apenas para leitura), P2-B (seleção documental) e P2-C1 (minuta **NÃO APROVADA**), preservando P2-C2/P3/P4 bloqueados.
- Relatos de inventário local carecem de logs técnicos brutos persistidos e exigem revalidação antes de instalação. PostgreSQL 17/Psycopg 3 permanecem candidatos; nenhum componente, SQL, PostgreSQL, Neon, CI, serviço ou dado factual foi operado neste CP.
- T2-A2 segue NOT_AUTHORIZED; T1/T2-A1, gates e bloqueios intactos. Próxima atividade documental: pacote de decisão P2-C1 sob novo `Prossiga`. STOP.


## 2026-10-21 — CP224: decisão de ambiente P2-C1 ainda pendente (Documento 199)

- Consolidadas três atividades documentais pós-CP223: pacote final P2-C1, ressalvas de persistência do ambiente e comparação entre ambiente local persistente A e temporário reproduzível B.
- **Nenhum ambiente selecionado, P2-C1 NOT_APPROVED e T2-A2 NOT_AUTHORIZED**; nenhuma instalação, teste, PostgreSQL/SQL, Neon, CI, cloud, dado factual ou gasto.
- Evidências locais prévias permanecem relatos não acompanhados de logs brutos persistidos. T1/T2-A1 e gates intactos; retomada documental mediante novo `Prossiga`. STOP.


## 2026-10-21 — CP225: novo projeto Neon Free sintético, sem execução T2-A2

- Documento 200 registra autorização expressa do proprietário para provisionar novo projeto `oes-d1-t2-a2-synthetic`, ID `tiny-pond-20086371`, PostgreSQL 18, plano Free, São Paulo, branch `synthetic-main`, banco `oes_t2a2_synthetic`. Projeto `oes-sandbox` anterior não modificado.
- Primeira tentativa com ajuste de suspensão recusada HTTP 412, sem criação; segunda operação com padrão do plano concluída. Endpoint read_write ativo na consulta, conexões públicas não bloqueadas e branch não protegida; preflight de segurança e custo ainda necessário.
- **T2-A2 não autorizado**; sem SQL, DDL, tabelas, dados, testes, CI ou alteração de gates. T1/T2-A1 históricos preservados. STOP.


## 2026-10-21 — CP226

N1 preparação por metadados e N1-B criação autorizada do papel `oes_t2a2_runtime` no Neon Free sintético. Documento 201; nenhum SQL, GRANT, senha, teste ou promoção T2-A2.


## 2026-10-21 — CP227: auditoria autorizada de privilégios Neon

Documento 202 consolida N1-C/N1-D1 (somente leitura): `oes_t2a2_runtime` possui CREATEDB/CREATEROLE, membership em neon_superuser e CREATE efetivo. `pg_stat_ssl.ssl=false` na sessão não demonstra ausência de TLS externo. Nenhuma correção, escrita, senha, ou alteração de gate; T2-A2 segue não autorizado.


## 2026-10-22 — CP228

Documento 203: papel `oes_t2a2_app` criado e verificado em Neon Free sintético após aprovação N1-D3. N1-D2 permanece não concluído. N1-E e T2-A2 não autorizados; gates preservados.


## 2026-10-22 — CP229: N1-E3 TLS externo validado

Documento 204 consolida execuções GitHub Actions 39732456492, 39734959697, 39735977591, 39736779486 (FAIL, diagnósticos progressivos) e 39737616716 (PASS, TLS do cliente `verify-full`, CA explícita, papel/banco corretos, uma consulta read-only). `pg_stat_ssl` permaneceu `SSL_FALSE` sem versão/cifra, registrado separadamente, sem afirmar transporte interno seguro. N1-E3 concluído estritamente para autenticação e TLS externo; T2-A2 segue NOT_AUTHORIZED.


## 2026-10-22 — CP230: fronteira PostgreSQL D1/T2-A2 documental

Documento 205 consolida A1–A3: modelo físico candidato com Scenario/Event/Receipt, matriz de ACL e autorizações, revisão adversarial F01–F07 = REVISE_BEFORE_IMPLEMENTATION_AUTHORIZATION. Nenhum SQL, Neon, CI, GRANT ou implementação. T2-A2 NOT_AUTHORIZED; gates, fases e limitações TLS N1-E3 inalterados. STOP.


## 2026-10-22 — CP231: pacote A2-G1 somente documental

Documento 206 consolida pós-CP230 A1–A3: resoluções propostas F01–F07, L1–L4, oráculos futuros O-01–O-10 e minuta de aprovação documental condicionada A2-G1 expressamente NÃO APROVADA. T2-A2 NOT_AUTHORIZED, nenhuma execução SQL, Neon, CI, GRANT, adaptador ou alteração de gates. STOP.


## 2026-10-22 — CP232: decisão expressa A2-G1 exclusivamente documental

Documento 207 registra decisão do proprietário de aprovar a arquitetura candidata A2-G1 **como referência documental condicionada**, sem aprovação operacional de T2-A2. F01–F07 apenas endereçados no desenho; L1–L4 vinculantes e O-01–O-10 não executados. T2-A2 NOT_AUTHORIZED; nenhuma implementação, SQL, DDL/DML/GRANT, CI ou conexão Neon nesta atividade; demais gates, fases e limitações N1-E3 preservados. Próximo passo exclusivamente documental A2-G2. STOP.


## 2026-10-22 — CP233: protocolo A2-G2/P e parecer adversarial

Documento 208 consolida atividades documentais A1–A3 pós-CP232: separação P1 metadados Neon / P2 catálogos SQL somente leitura / E criação futura com autorizações independentes, matriz PF-01–PF-10, riscos PA-01–PA-08 (2 críticos, 4 altos, 2 moderados) e critérios AC-01–AC-10. Resultado REVISE_BEFORE_OPERATIONAL_AUTHORIZATION. A2-G1 continua aprovado apenas documentalmente, P1/P2/E e T2-A2 não autorizados; nenhuma conexão Neon, SQL, CI, GRANT, DDL/DML, implementação, teste ou custo novo. Gates e histórico preservados. STOP.


## 2026-10-22 — CP234: allowlist P1 e minuta sem autorização

Documento 209 consolida A1–A3 pós-CP233, com três operações Neon de leitura de metadados candidatas (describe_project, get_branch, get_postgres_database), parâmetros fixos, uma chamada cada, exclusão inicial das ferramentas de endpoints, revisão R1–R4 e bloqueio diante de condição financeira não comprovada. P1/P2/E e T2-A2 NOT_AUTHORIZED; A2-G1 permanece aprovação exclusivamente documental condicionada. Nenhum Neon, SQL, CI, teste, GRANT, DDL/DML, implementação ou gasto foi realizado. STOP.


## 2026-10-22 — CP235: simplificação de controle financeiro Free e minuta P1

Documento 210 registra manifestação do proprietário sobre capacidade gratuita do plano Neon Free e ausência de cartão; substitui prospectivamente a condição de provar gratuidade de cada consulta GET por governança proporcional (sem contratação, upgrade, cartão ou serviço pago; monitorar quotas e STOP diante de custo ou limite). Conserva Docs 208–209 históricos. Minuta P1 de três operações administrativas de leitura permanece NOT_AUTHORIZED; P2/E/T2-A2 não autorizados; nenhum acesso Neon/SQL/CI ou implementação nesta publicação. STOP.


## 2026-10-22 — CP236: política transversal para serviços gratuitos

Documento 211 formaliza, por decisão do proprietário, utilização proporcional de recursos Free em serviços previamente autorizados: sem aprovação financeira por consulta, execução ou consumo ordinário; repetição justificada permitida, sem loops; acompanhamento de quotas e STOP em limite material; upgrade/serviços pagos/cartão/cobrança exigem autorização expressa. Precedência prospectiva financeira sobre restrições pontuais Docs 208–210, preservando história e gates. P1/P2/E/T2-A2 continuam NOT_AUTHORIZED, nenhuma operação Neon/SQL/CI nesta publicação. STOP.


## 2026-10-22 — CP237: decisão expressa e evidências Neon P1

Documento 212 formaliza aprovação do proprietário A2-G2/P1 e execução administrativa proporcional de leitura via plugin Neon: projeto/branch/banco confirmados, owner nominal, endpoint/branch/rede e consumo observados, sem segredos. Limites: billing/quotas, privilégios SQL, ACL e TLS interno não comprovados. P1 COMPLETED_WITH_LIMITATIONS; P2/E/T2-A2 NOT_AUTHORIZED; nenhum SQL, DDL/DML/GRANT, alteração de infraestrutura, CI, testes ou gasto pago. Próxima etapa documental P2. STOP.


## 2026-10-22 — CP238: P2 autorizado e executado somente leitura

Documento 213 consolida autorização expressa e resultados Q01–Q07 em Neon PostgreSQL, com role app restrito, transação READ ONLY/REPEATABLE READ, namespace/objetos ausentes e CREATE efetivo do owner. Achados: privilégios elevados de owner/runtime, PUBLIC CONNECT/TEMP, limitações de TLS e de visibilidade. A2-G2/E e T2-A2 NOT_AUTHORIZED; nenhum DDL/DML/GRANT, CI ou alteração de infraestrutura nesta publicação. STOP.


## 2026-10-22 — CP239: execução estrutural A2-G2/E documentada

Documento 214 consolida aprovação expressa, Freshness Gate, preflight owner/schema, transação de DDL somente para schema e três tabelas vazias e verificações de ownership, constraints, PK/FK, índices implícitos, zero registros e ACL restrita. DDL compatível com contrato genérico T2-A1, sem CHECK events obrigatório ou formato SHA256 universal. Nenhum GRANT/REVOKE, dado sintético ou real, CI, adaptador ou alteração de infraestrutura. A2-G3–G5/T2-A2 NOT_AUTHORIZED; STOP.


## 2026-10-22 — CP240: A2-G3 permissões mínimas autorizadas, executadas e verificadas

Documento 215 formaliza decisão expressa, Freshness Gate e execução Neon de cinco GRANTs estritamente para oes_t2a2_app; pós-verificação demonstrou permissões positivas e negativas, restrição UPDATE por coluna e tabelas vazias. Sem DDL novo, DML, REVOKE, ALTER ROLE, CI, adaptador ou dados. A2-G4/G5/T2-A2 NOT_AUTHORIZED; próxima atividade documental A2-G4. STOP.

## 2026-10-22 — CP241: contrato candidato A2-G4 consolidado documentalmente

Documento 216 consolida quatro atividades documentais A1–A4 pós-CP240: interface Repository/UoW PostgreSQL, isolamento/concorrência e criação por colisão, estado/evento/recibo atômicos, idempotência, confirmação incerta, replay, compatibilidade Python/JSONB e mínimo privilégio. Revisão adversarial RA-01–RA-10 e ajustes RF-01–RF-05 permanecem hipóteses/condições **não validadas operacionalmente**. Parecer suficiente para persistência documental, **não para implementação**. Sem código, SQL, Neon, drivers, CI, fixtures, novos grants ou custos; A2-G4/G5/T2-A2 `NOT_AUTHORIZED`, T1 36/T2-A1 75 apenas PASS históricos, Fase4 NOT_READY, Fase5 NOT_STARTED e 36 migrations UNREVIEWED. Próxima atividade sob novo Prossiga: proposta documental estrita de decisão A2-G4; STOP.

## 2026-10-22 — CP242: proposta documental de autorização estática A2-G4

Documento 217 consolida A1–A4 pós-CP241: minuta de autorização `PROPOSED_NOT_APPROVED` para seis arquivos Python isolados, revisão adversarial AA-01–AA-09 e condições AF-01–AF-05. AF-03 exige decisão expressa sobre referência de Psycopg 3 ou exceção estática limitada antes de qualquer autorização técnica. Separadas identidade semântica/hierarquia de exceções, commit explícito e resultado incerto, JSONB, dependências, fronteira de arquivos técnicos e governança. Sem implementação, driver, import operacional, SQL, Neon, CI, testes, dados, grants ou serviços pagos; A2-G4/G5/T2-A2 `NOT_AUTHORIZED`. Evidências T1 36/T2-A1 75 apenas históricas; Fase4 NOT_READY, Fase5 NOT_STARTED, 36 migrations UNREVIEWED. Próxima atividade somente documental de deliberação sob `Prossiga`; STOP.

## 2026-10-22 — CP243: aprovação expressa restrita A2-G4 estática

Documento 218 registra aprovação do proprietário da fórmula `ISOLATED_POSTGRESQL_ADAPTER_CODE_ONLY / PSYCOPG_3_3_6_STATIC_REFERENCE`. Apenas criação futura, revisão estática e publicação de seis arquivos técnicos em `prototypes/d1_t2/a2/`; nenhum arquivo do adaptador criado neste checkpoint. AF-03 fechado **somente como referência de API**, não como instalação/distribuição operacional. Proibidas execução, imports operacionais, drivers, testes, CI, SQL, Neon, fixtures, grants, custos ou promoção; A2-G5/T2-A2 runtime NOT_AUTHORIZED. Próximo passo sob `Prossiga`: implementação estática delimitada; STOP.

## 2026-10-22 — CP244: A2-G4 implementação estática em staging, publicação bloqueada

Documento 219 consolida A1–A6 pós-CP243 e a decisão de persistir somente documentação. Seis arquivos A2-G4 preparados localmente **não foram publicados**; verificados hashes de staging, sem alegação de durabilidade no GitHub. Revisões adversariais SA-01–SA-10: **SA-02 crítico REABERTO** (retry de criação após `23505` mesmo sem rollback comprovado), SA-05/SA-06/SA-08 ALTA, SA-07/SA-10 MODERADA; SA-01/SA-03/SA-04/SA-09 com mitigações estáticas ainda não testadas. Aprovação estrita de código estático Documento 218 preservada; sem aceitação da implementação, testes, imports operacionais, driver, CI, SQL, Neon, grants, fixtures ou custos. A2-G5/runtime T2-A2 NOT_AUTHORIZED; T1 36/T2-A1 75 históricos PASS, Fase4 NOT_READY, Fase5 NOT_STARTED, 36 migrations UNREVIEWED. Próximo `Prossiga`: remediação estática SA-02. STOP.

## 2026-10-22 — CP245: revisão A2-G4 pós-CP244 e bloqueio SA-11 (somente documental)

Documento 220 e handoff CP245 consolidam A1–A6 pós-CP244: correção textual SA-02 e refinamentos de posse/fechamento, exceção `CommitConfirmedCleanupFailed` para limpeza falha após COMMIT confirmado, revisões adversariais e **SA-11 NOVO BLOQUEADOR ALTO** (erro pré-COMMIT seguido de rollback falho em `__exit__` sem diagnóstico tipado obrigatório). SA-02 condicionada a SA-05; SA-06 mitigada só parcialmente; SA-05/07/08/10 pendentes, SA-03 parcial. **Não publicar os seis arquivos técnicos**: seguem somente em staging local, com hashes documentais. Nenhuma execução/import/compilação, testes/CI, Psycopg instalado, SQL, Neon, grants, fixture ou custo. A2-G4 código estático autorizado, porém não aceito/publicado; A2-G5/runtime T2-A2 NOT_AUTHORIZED. T1 36/T2-A1 75 históricos, Fase4 NOT_READY, Fase5 NOT_STARTED, 36 migrations UNREVIEWED. Próximo `Prossiga`: correção estática SA-11. STOP.

## 2026-10-22 — CP246: revisões SA-11, SA-12 e SA-06 pós-CP245 (somente documental)

Documento 221 e handoff CP246 consolidam A1–A6 pós-CP245: `RollbackNotConfirmed` tipada na saída pré-COMMIT (SA-11), `ConnectionCloseNotConfirmed` para encerramento após rollback retornado (SA-12), revisão adversarial das duas, e diagnósticos `close_error`/`close_observation_error`/`connection_closed_observed` em `CommitOutcomeUnknown` no fluxo canônico (SA-06). **Mitigações apenas estáticas**; SA-06 permanece aberta para reconciliação/cobertura, SA-05/07/08/10 abertas, SA-03 parcial e SA-02 dependente de SA-05. Seis arquivos A2-G4 continuam apenas em staging com hashes no Documento 221, **sem publicação técnica ou aceitação**. Nenhum import/compilação/execução, testes/CI, instalação de Psycopg, SQL/Neon, grants, dados reais ou custos. A2-G5/T2-A2 runtime NOT_AUTHORIZED; T1 36/T2-A1 75 PASS históricos, Fase 4 NOT_READY, Fase 5 NOT_STARTED, 36 migrations UNREVIEWED. Próximo `Prossiga`: triagem estática SA-05. STOP.

## 2026-10-22 — CP247: fábrica dedicada e revisão SA05-R1/R2/R3 (somente documental)

Documento 222 e handoff CP247 consolidam A1–A7 pós-CP246: triagem SA-05, introdução de `DedicatedConnectionFactory`, consumo one-shot da Unit of Work antes de obtenção, `ConnectionAcquisitionError` para aquisição inválida e preflight de `execute/rollback/commit/close`; revisões adversariais e mitigação textual de SA05-R1/R2/R3. **SA-05 permanece ABERTA/ALTA**, porque contrato nominal/interface não provam exclusividade, sessão, role, banco ou TLS. SA-02 condicionada a SA-05; SA-03 parcial; SA-06/07/08/10 abertas, SA-11/12 apenas mitigadas estaticamente. **Nenhum dos seis arquivos técnicos em staging foi publicado**; hashes locais no Documento 222, sem garantia de durabilidade fora da conversa. Sem importação/compilação/execução, testes/CI, SQL/Neon, driver, grants, dados reais ou custos; A2-G4 não aceita; A2-G5/T2-A2 operacional NOT_AUTHORIZED. T1 36/T2-A1 75 PASS históricos; Fase4 NOT_READY, Fase5 NOT_STARTED, 36 migrations UNREVIEWED. Próximo `Prossiga`: triagem estática SA-07 JSONB. STOP.

## 2026-10-22 — CP248: preservação segregada A2-G4 em branch independente (somente documental)

Documento 223 e handoff CP248 registram a aprovação expressa do proprietário para **branch de preservação** `preservation/oes-d1-t2-a2-g4-cp247-unvalidated` no commit `96f16ec908b3f0f28199d841c90da471aa9e0ce1`, descendente direto do CP247 `7f3b25aa5563455a98e01c7c358118dfe9c38546`: seis arquivos técnicos idênticos ao staging, manifesto de blobs Git auditável; a branch pode ser recuperada sem depender da conversa. **Nenhum arquivo de código A2-G4 foi introduzido em `main`**; sem PR, merge, execução/import/compilação, testes/CI, SQL/Neon, driver, grants, fixture ou custos. Preservar a classificação **experimental/não validado**, A2-G4 somente código estático aprovado ainda não aceito, A2-G5/T2-A2 runtime NOT_AUTHORIZED. Branch não considerada protegida contra exclusão sem regra separada. SA-05 global ALTA/aberta (R1/R2/R3 mitigadas estaticamente); SA-02 condicionada; SA-03 parcial; SA-06/07/08/10 abertas; SA-11/12 somente mitigadas estaticamente. T1 36 e T2-A1 75 PASS históricos, Fase4 NOT_READY, Fase5 NOT_STARTED, 36 migrations UNREVIEWED. Próxima atividade sob novo `Prossiga`: triagem estática SA-07/JSONB numérico a partir do commit preservado. STOP.

## 2026-10-22 — CP249: política SA-07/JSONB numérico (somente documental)

Documento 224 e handoff CP249 consolidam A1–A5 pós-CP248 (triagem SA07-N1/N2/N3, quatro comandos `cycle_no: int`, valores `True`/`1`/`1.0`, extremos e não finitos, política sem coerção/fingerprint T1 intacto, revisão adversarial AV-01–AV-08). Ordem: consultas SQL podem anteceder normalização JSONB e `encoded(payload)` pode falhar antes do codec. SA-07 ABERTA/MODERADA; nenhuma implementação/teste novo. Branch `preservation/oes-d1-t2-a2-g4-cp247-unvalidated`, commit `96f16ec908b3f0f28199d841c90da471aa9e0ce1` preservados; `main` não contém `a2/`. A2-G4 não aceita, A2-G5/runtime NOT_AUTHORIZED. SA-05 aberta/alta, SA-03 parcial, SA-06/08/10 abertas; T1 36/T2-A1 75 PASS históricos, Fase4 NOT_READY, Fase5 NOT_STARTED, 36 migrações UNREVIEWED. Sem importação/compilação/execução, testes/CI, driver, SQL/Neon, grants ou custos. Próximo `Prossiga`: triagem estática SA-08. STOP.

## 2026-10-22 — CP250: SA-08 recibos, idempotência e replay (documental)

Documento 225 e handoff CP250 consolidam cinco atividades A1–A5 pós-CP249: triagem SA08-R1/R2/R3, invariantes I-01–I-07, revisão adversarial AV08-01/02/03, mitigação proporcional e sua revisão adversarial. Validação estrutural de revisão/evento/recibo não prova fidelidade semântica. Criação repetida devolve snapshot corrente e demais quatro comandos retornam respostas históricas; fingerprints antigos não genericamente reconstruíveis sem payload original. **SA-08 ABERTA/ALTA**, nenhuma implementação, teste PASS ou aceitação. Código técnico exclusivamente na branch `preservation/oes-d1-t2-a2-g4-cp247-unvalidated`, commit `96f16ec908b3f0f28199d841c90da471aa9e0ce1`, inalterada; `main` sem `a2/`. A2-G4 não aceita, A2-G5/runtime NOT_AUTHORIZED. SA-05 alta aberta, SA-06 e SA-10 abertas, SA-07 moderada aberta. T1 36 e T2-A1 75 PASS históricos, Fase4 NOT_READY, Fase5 NOT_STARTED, 36 migrations UNREVIEWED. Sem import/compilação/execução, CI, SQL/Neon, grants, driver, dados reais ou custos. Próximo `Prossiga`: triagem estática SA-10 SQLSTATE. STOP.

## 2026-10-22 — CP251: mudança aprovada de estratégia para conclusão proporcional D1/T2-A2

Documento 226 e handoff CP251 formalizam decisão do usuário: interromper rodadas sucessivas de revisão documental com ganho marginal decrescente; acompanhar avanços por defeito demonstrado, correção/validação **autorizadas**, decisão de contrato ou gate. Próxima atividade única passa a ser avaliação integrada do caminho mínimo para encerramento **estático** A2-G4, reutilizando SA-05/06/07/08/10; não iniciar triagem SA-10 isolada. Proteções permanecem: Freshness Gate, `Prossiga` = uma atividade e STOP, checkpoints 3–5 atividades, sem execução/CI/SQL/Neon/driver/testes, e nenhum aumento de autorização. Branch de preservação `preservation/oes-d1-t2-a2-g4-cp247-unvalidated` no commit `96f16ec908b3f0f28199d841c90da471aa9e0ce1` intocada; `main` sem `a2/`. SA-05 alta/aberta, SA-07 moderada/aberta, SA-08 alta/aberta, SA-06/10 abertas. A2-G4 não aceita, A2-G5/runtime NOT_AUTHORIZED. T1 36/T2-A1 75 PASS históricos. STOP.

## 2026-10-22 — CP252: reescopo D1 aprovado, A2-G4 diferido (documental)

Documento 227 e handoff CP252 formalizam aprovação: T1 e T2-A1 mantêm encerramentos técnicos restritos e PASS históricos, T2-A2/A2-G4 passa a DEFERRED_BY_APPROVED_RESCOPE/NOT_TECHNICALLY_ACCEPTED; persistência real aguarda decisão de stack. D1 global não encerrado; nenhuma garantia PostgreSQL nem risco SA-05/06/07/08/10 foi declarada resolvida. A2-G5/runtime NOT_AUTHORIZED, SA-02 dependente, SA-03 parcial, SA-11/12 somente estáticos. Código A2 permanece exclusivamente na branch de preservação `preservation/oes-d1-t2-a2-g4-cp247-unvalidated`, commit `96f16ec908b3f0f28199d841c90da471aa9e0ce1`; `main` sem `a2/`. Nenhum código, import, compilação, execução, CI, SQL/Neon, migration, grant, driver, custos, D2 ou gate novo. Próximo `Prossiga`: inventário de entregas/lacunas demonstrador reescopado. STOP.

## 2026-10-23 — CP253: encerramento restrito aprovado do demonstrador D1 reescopado

Documento 228, handoff CP253 e decisão expressa do proprietário consolidam D1-R1 (inventário), D1-R2 (suficiência por inspeção estática) e D1-R3 (proposta e aprovação). **Somente o demonstrador sintético D1 reescopado** recebe `CLOSED_SYNTHETIC_IN_MEMORY_DEMONSTRATOR_ONLY`; não houve encerramento global do desenho D1 originalmente abrangente, homologação científica ou aprovação operacional. T1 `CLOSED_SYNTHETIC_LOCAL_ONLY` (36 PASS históricos) e T2-A1 `CLOSED_SYNTHETIC_IN_MEMORY_ONLY` (75 PASS históricos incluindo T1) preservados; S1–S6 limitados a dados sintéticos locais. **Nenhum teste novo, execução, código ou validação de produção.** T2-A2/A2-G4 `DEFERRED_BY_APPROVED_RESCOPE / NOT_TECHNICALLY_ACCEPTED`, A2-G5/runtime `NOT_AUTHORIZED`, branch experimental preservada sem merge; SA-05/06/07/08/10 continuam abertos/diferidos. D2 factual diferido, Fase 4 `NOT_READY`, Fase 5 `NOT_STARTED`, 36 migrações `UNREVIEWED`. Sem SQL/Neon/driver/CI/cloud/deploy/dados factuais/serviços pagos ou promoção de gates. Próxima atividade: somente propor a prioridade seguinte para decisão expressa do proprietário. STOP.

## 2026-10-23 — CP254: D2-P0 aprovado e preparação científica consolidada

Documento 229 e handoff CP254 formalizam aprovação expressa de `D2-P0 / SCIENTIFIC_PILOT_SCOPING_ONLY`, somente documental. A1 selecionou preliminarmente a Ficha N2 dCBT-I `OES-P-2026-000401` entre casos N0/N1/N2/N3; A2 especificou PICO, baseline OES 2026-10-04, fontes candidatas, elegibilidade, deduplicação, metadados mínimos e critérios de sucesso/interrupção; A3 avaliou viabilidade `FEASIBLE_WITH_BOUNDED_OPERATIONAL_AUTHORIZATION`, não prontidão operacional. D2-E1 `FIRST_FACTUAL_RETRIEVAL_READ_ONLY` permanece apenas proposta `NOT_AUTHORIZED`. Nenhuma pesquisa factual, coleta, teste, código, CI, SQL/Neon, nuvem, serviço pago ou modificação de gates. D1 encerrado apenas como demonstrador sintético reescopado; T2-A2/A2-G4 diferido/não aceito, A2-G5/runtime não autorizado, riscos SA abertos/diferidos, Fase 4 NOT_READY, Fase 5 NOT_STARTED, 36 migrations UNREVIEWED. Próxima atividade: propor autorização D2-E1 delimitada, sem executar busca. STOP.

## 2026-10-23 — CP255: D2-E1 parcial, impedimento de busca estruturada

Documento 230 e handoff CP255 registram autorização D2-E1 PubMed de leitura, identificações individuais de quatro PMIDs-semente e cinco registros exploratórios **relatados em conversa**; busca combinada com contagem/export reproduzível não verificada por indisponibilidade instrumental da E-utilities e da interface parametrizada. `D2_E1_PARTIAL_RETRIEVAL_SEARCH_REPRODUCIBILITY_NOT_VERIFIED`, sem validação científica, deduplicação completa, alteração da Ficha ou promoção de gates. **ChatGPT Work explicitamente excluído pelo proprietário**. Evitar repetição de tentativas; alternativa futura condicional de export nativo por navegador comum, sem stack ou conector próprio. D1 sintético restrito, A2-G4 diferido, Fase 4 NOT_READY, Fase 5 NOT_STARTED, 36 migrations UNREVIEWED e riscos inalterados. STOP.

## 2026-10-23 — CP256: cliente NCBI e prova conectada aprovada

Documento 231 e handoff CP256 consolidam D2-E2/A1 (Python E-utilities com testes locais) e D2-E2/A2 aprovado `SINGLE_CONNECTED_NCBI_PROBE`. Run manual GitHub Actions **39977371270** `success`, 11/11 testes PASS, 4/4 PMIDs-semente recuperados, ESearch literal/contagem 1 e ESummary de um registro (Shaffer PMID 42841437) em 2026-10-05 a 2026-10-23. `D2_E2_CONNECTED_NCBI_RETRIEVAL_PASS` exclusivamente para recuperação técnica pontual; não comprova busca exaustiva, elegibilidade, impacto, certeza, atualização da Ficha ou gate. Limitação anterior CP255 resolvida instrumentalmente. Sem SQL/Neon, Work, serviço pago, implantação ou alterações científicas. D1 e riscos/gates anteriores preservados. STOP.

## 2026-10-23 — CP257: preservação de continuidade científica D2-E3/A1

Handoff CP257 (preventivo, **sem encerrar conversa**) consolida Documentos 232/233 e a triagem dirigida Shaffer com suplemento original recebido: 10 RCTs, 12 contrastes, uma comparação educacional não aderente (Christensen/HealthWatch), dois estudos multiarm, populações especiais e limitações de JBI. `D2_E3_A1_SHAFFER_STUDY_SET_RECONCILED / PICO_ELIGIBILITY_PARTIAL / SCIENTIFIC_MATERIALITY_NOT_ASSESSED`. ZIP-fonte em **Biblioteca pessoal** `/OES/source-supplements/supplementary_material_zsag264.zip` (SHA-256 `d361ebf72e0b37c7d0bb0cb4adda0d61fac336e152e9371620278c419c8c7140`), não redistribuído pelo GitHub público. Nenhuma nova execução PubMed/CI, alteração de Ficha, GRADE, currentness, gates, Neon ou SQL. D1 e bloqueios Fase 4/Fase 5 preservados. Próxima atividade: delimitar elegibilidade/aplicabilidade focal, condicionando appraisal e atualização a autorização própria. STOP.

## 2026-10-23 — CP258: avaliação focal de Zhou/Nazem sem alteração do produto

Após CP257, `docs/governance/234-d2-e3-a2-triagem-focal-pico-estudos-shaffer.md` recebeu matriz de cinco estudos e adendo de sobreposição com Hwang/Nazari; Documento 235 publicado após autorização expressa para avaliações registra análise preliminar de cinco domínios RoB 2 em Zhou (2022) e Nazem (2023) para ISI no primeiro pós. D3 perdas relevantes; julgamento `AT_LEAST_SOME_CONCERNS` em ambos e RoB 2 formal independente **não concluído**. Nenhum RCT pós-baseline OES demonstrado neste conjunto nem alteração material de direção; discrepância editorial em Nazem (IC de seguimento) registrada. CP258 é checkpoint proporcional de continuidade, conversa permanece aberta. Sem alteração Ficha N2, GRADE, certeza, currentness, assurance, gates, CI, Neon/SQL ou serviços pagos. Próximo ato: deliberação sobre documentação incremental restrita no corpus N2, exigindo autorização expressa para alterar documentos de produto. STOP.

## 2026-10-23 — CP259: conclusão documental restrita de D2-E3

Após CP258, proprietário autorizou adendo mínimo de rastreabilidade Zhou/Nazem no Documento 49, seção 14, mantendo todo o histórico de busca/baseline 2026-10-04 e nenhuma estimativa alterada. Documento 236 fecha exclusivamente a etapa D2-E3 de identificação Shaffer, leitura de suplemento, reconciliação de dez RCTs/12 contrastes, triagem focal de cinco estudos, pré-appraisal Zhou/Nazem e rastreabilidade do inventário. Estado **`D2_E3_CLOSED_RESTRICTED_DOCUMENTARY_RECONCILIATION_ONLY`**. Sem garantia de revisão independente, exaustividade, nova meta-análise, mudança científica material, atualizações de Ficha N2, GRADE, currentness, assurance ou gates. D1, Fase 4 NOT_READY, Fase 5 NOT_STARTED, SA e 36 migrations inalterados. Handoff/ponteiro CP259 persistidos; conversa atual permanece aberta. Próxima deliberação: priorizar próximo avanço factual proporcional D2, **sem execução por inferência**. STOP.

## 2026-10-23 — CP260: critério metodológico-documental passa a determinar encerramento da Fase 4

Decisão expressa do proprietário: encerramento da Fase 4 — Protocolo de Atualização **dependerá da aceitação metodológica e documental**, com parecer integrado e autorização expressa de fechamento, **não** de produção ou M3. **Documento 237** formaliza a decisão, seis critérios `F4-C01–F4-C06`, relação com matriz SF-01–SF-14, runbook R0–R8, cenários AT-01–AT-12 e ressalvas AT-05/09/12. **Aprovação do critério não é fechamento imediato da fase**: `PHASE_4_DOCUMENTARY_METHODOLOGICAL_EXIT_CRITERION_APPROVED / PHASE_4_CLOSURE_PENDING`; readiness operacional `NOT_READY`, Fase 5 `NOT_STARTED`. Pendências de especialistas, evidência normativa temporal, migrações, BRGs/SA, backup e operação continuam obrigatórias **antes de atividades de risco correspondentes**; nenhuma mutação Neon/SQL/CI, atualização científica ou gasto. CP260 e ponteiro canônico ativados; conversa aberta. Próximo ato: matriz de evidências documentais F4-C01–F4-C06, seguida de gate próprio. STOP.

## 2026-10-23 — CP261: gate final PASS_DOCUMENTARY_ONLY da Fase 4 aprovado

O proprietário aprovou expressamente a minuta do Documento 239 com **“Minuta aprovada.”** O **Documento 240** registra a decisão final `APPROVED — OES / F4-FINAL-GATE / PASS_DOCUMENTARY_ONLY`, vinculada às condições **C1–C6**, após o critério Doc. 237 e a matriz de evidências Doc. 238. **Fase 4 — Protocolo de Atualização: `CLOSED_METHODOLOGICAL_DOCUMENTARY_ONLY`**. Verificação da coerência metodológica dos 14 SF e 12 AT (9 sem ressalva documental adicional; 3 guardas AT-05/09/12), **sem execução end-to-end dos cenários, sem revisão científica independente**, sem homologação de produção.

Persistem: Fase 5 `NOT_STARTED`, readiness operacional `NOT_READY`, M3 `BLOCKED`, calibração temporal normativa incompleta, 36 migrations `UNREVIEWED`, BRG-03/06/07/08 bloqueados, BRG-09 parcial, SA-05/06/07/08/10 abertos/diferidos, D1 in-memory sintético restrito, D2 factual global parcial, Ficha N2 A2 interna, GRADE, ProductVersion, currentness e assurance inalterados. **Nenhuma CI, coleta factual, Neon/SQL, implantação ou serviço pago foi autorizado/executado** neste gate. CP261 e ponteiro oficial atualizados; conversa aberta. Próxima ação: deliberação proporcional das prioridades após Fase 4, não iniciar Fase 5 por inferência. STOP.

## 2026-10-23 — Pós-CP261: prioridade D2 multifonte e preflight ClinicalTrials.gov

O proprietário aprovou a prioridade proposta no Documento 241 (`D2_MULTISOURCE_READ_ONLY_FIRST`) e autorizou `Prossiga` para preparar somente o preflight documental. O **Documento 242** fixa a API v2 e parâmetros candidatos, uma página de no máximo 20 registros, até três NCT de controle mediante autorização posterior, rastreabilidade/limites de paginação, critérios PASS/PARTIAL/STOP e minuta de autorização conectada. A documentação pública da API foi consultada, mas **nenhum endpoint de estudos foi chamado**, nenhum resultado clínico/ensaio novo afirmado, nenhum código/CI, Neon/SQL, custeio ou alteração de Ficha/certeza/currentness/gates. `D2_CTGOV_PREFLIGHT_DOCUMENTARY_COMPLETE / CONNECTED_PROBE_NOT_AUTHORIZED`. Fase 4 permanece fechada somente metodológica/documentalmente, Fase 5 NOT_STARTED e CP261 vigente. Próximo passo: aprovação específica do pacote de leitura pública ou revisão proporcional do escopo. STOP.

## 2026-10-23 — CP262: primeira tentativa conectada ClinicalTrials.gov encerrada indeterminada

O proprietário aprovou a primeira consulta pública ClinicalTrials.gov conforme Doc. 242. A ferramenta de abertura de URL recusou o acesso ao endpoint `/api/v2/studies` antes de expor resposta HTTP/JSON: tentativa inicial com `&` mal codificado e tentativa com URL corretamente codificada, ambas inacessíveis **por esta ferramenta**. **Documento 243:** `D2_CTGOV_E1_STOP_TOOL_URL_INACCESSIBLE / SOURCE_RESPONSE_NOT_OBSERVED`. Sem status HTTP, `totalCount`, NCT, `returned_count` ou timestamp da fonte; não interpretar como `0` resultados ou indisponibilidade comprovada do serviço. Nenhum lookup NCT complementar ou retry em outro mecanismo; nenhuma mudança da Ficha, currentness, assurance, GRADE, gates, CI, Neon/SQL, serviço pago ou Fase 5. **CP262** consolidado; Fase 4 continua encerrada só metodológica/documentalmente, prontidão operacional `NOT_READY`. Próxima decisão: escolher conscientemente caminho alternativo de consulta com nova autorização, export oficial do titular ou diferimento. STOP.

## 2026-10-23 — CP263: GET HTTP direto ClinicalTrials.gov sem resolução DNS

Após autorização expressa do proprietário **“Execução http autorizada”**, executado **um** `curl GET` com parâmetros do Documento 242, no ambiente efêmero, 2026-10-23T20:33:01Z. Saída `curl: (6) Could not resolve host: clinicaltrials.gov`, status interno HTTP `000` = **nenhuma resposta de fonte observada**; zero bytes, `totalCount`, `returned_count`, NCT e UTC da fonte desconhecidos. **Documento 244** `D2_CTGOV_E2_STOP_DNS_IN_EXECUTOR`: não atribuir indisponibilidade à API nem zero resultados. Nenhum retry nem três lookups opcionais, sem código/CI/Neon/SQL, custos ou alteração científica. Handoff CP263 criado e ponteiro atualizado; Fase 4 somente metodológica/documental encerrada, D2 parcial, Fase 5 NOT_STARTED. Próximo ato: deliberação de alternativa de rede/export ou diferimento, sem execução por inferência. STOP.

## 2026-10-23 — CP264: workflow ClinicalTrials.gov criado após aprovação, execução ainda pendente

O proprietário declarou **“Workflow aprovado.”** para `D2-CTGOV-E3/ONE_SHOT_GITHUB_ACTIONS_PUBLIC_GET` do Doc. 245: criado na `main` o workflow único `.github/workflows/d2-ctgov-single-public-get.yml` (commit `aaebd17b4246c2623c36954d8bedc01795eb4912`), manual `workflow_dispatch`, `contents: read`, sem checkout, dependências externas, segredos ou serviços pagos. No máximo um `GET` ClinicalTrials.gov de 20 registros, sem retries, redirecionamentos ou NCT lookups, com UTC, status/JSON público mínimo no job. **Documento 246** registra `WORKFLOW_CREATED_DISPATCH_PENDING`: a integração GitHub desta conversa não oferece ação de disparo; **nenhuma execução de ClinicalTrials.gov realizada**, nenhum HTTP da fonte ou contagem científica verificada. Nenhuma CI adicional foi acionada pelo assistente, nenhum Neon/SQL/alteração de Ficha/GRADE/currentness/assurance/M3/Fase 5. Handoff **CP264** ativado. Próximo passo: um disparo manual já autorizado pelo proprietário e conferência do run, sem rerun automático. STOP.

## 2026-10-23 — CP265: primeira recuperação estruturada ClinicalTrials.gov, 20/87 registros na consulta literal

Proprietário forneceu [GitHub Actions run 40021883998](https://github.com/rogerio-raposo/observatorio-evidencias-saude/actions/runs/40021883998), gatilho `workflow_dispatch`, `run_attempt=1`, `completed/success`, head `546c14219ae20a60c110372d96868dcb5602fccf`. Conector GitHub verificou job/logs: **um GET autorizado**, `HTTP 200`, `Content-Type application/json`, `630386` bytes; `totalCount=87`, `returned_count=20`, `nextPageToken=true`, `PARTIAL_FIRST_PAGE_ONLY`. **Documento 247** registra 20 NCTs, incluindo três já conhecidos (Zhou, OASIS, Verlinden) e limites; registro Nazem não apareceu na primeira página, o que não prova ausência no banco ou na PICO. Sem deduplicação por ensaio, seleção de elegibilidade, appraisal científico ou cobertura sistemática; não extrair conclusões clínicas de IDs. **Único disparo autorizado consumido**, nenhum rerun ou consulta de segunda página. Fase 4 metodológica/documental encerrada, D2 factual global parcial, Fase 5 `NOT_STARTED`; M3, Ficha N2, assurance, currentness, GRADE, ProductVersion, BRGs/SA, 36 migrations e Neon/SQL inalterados. Handoff CP265 e ponteiro canônico ativados. Próxima atividade: conciliação documental limitada dos IDs recuperados, somente após `Prossiga`; STOP.
