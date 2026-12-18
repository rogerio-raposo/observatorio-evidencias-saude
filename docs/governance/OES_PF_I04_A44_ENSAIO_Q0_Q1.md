# PF-I04-A4.4 — Roteiro do ensaio supervisionado Q0 → Q1

## Decisão de 17/12/2026 — A4.6 em três etapas

O responsável aprovou a separação dos objetivos segundo o [Documento 362, seção 5.2](362-decisao-simplificacao-proporcional-governanca-tecnica-oes-cp329.md). As três etapas foram concluídas em 18/12/2026. A seção histórica abaixo preserva os critérios técnicos aplicáveis. **Nenhuma janela de execução está aberta.**

| Etapa | Pergunta e procedimento | Evidência necessária |
| --- | --- | --- |
| A4.6-A · Persistência | Uma única proposta Q1 pelo executor Django existente, sem concorrência induzida nem controlador adicional. | Revisão independente confirma Q0 v1 histórica, Q1 v2 corrente com validade em aberto, vínculo direto entre versões, texto original preservado e exatamente um recibo por comando. |
| A4.6-B · Idempotência | Só após confirmar A, reapresentar sequencialmente o mesmo comando e testar divergência de conteúdo com a mesma chave. | Mesmo resultado no replay, conflito na divergência e identidades e contagens inalteradas na revisão. Replay planejado não é repetição após falha incerta. |
| A4.6-C · Concorrência | Usar cenário adequado à primeira transição concorrente, com nova questão sintética se necessário. Reaproveitar a evidência de espera do V7 dentro do seu alcance. | Demonstrar espera, uma única transição e replay pelo segundo processo, com leitura independente. Um recibo já existente não demonstra disputa pela criação. Distinguir PostgreSQL descartável de Neon. |

**Evidência acumulada.** O V7 demonstrou B aguardando o lock de A. A parou sem confirmação de persistência. No V8, o prazo de nove segundos incluiu a preparação de B e a abertura do observador. O prazo expirou sem comprovação da espera. A simulação offline reproduziu esse resultado com e sem bloqueio simulado. A causa das interrupções permanece indeterminada. Nas reconciliações, Q0 foi verificada com um recibo v1, sem recibo Q1, sessões writer ou locks advisory remanescentes. A concorrência completa segue pendente.

### 18/12/2026 — A4.6-A concluída no Neon

A primeira tentativa simples terminou em `HOLD` sem confirmação. A leitura posterior encontrou Q0 vigente e nenhum recibo Q1. A auditoria offline reproduziu SQL inválido no bloqueio da versão. O [PR #61](https://github.com/rogerio-raposo/observatorio-evidencias-saude/pull/61) manteve `FOR UPDATE` e removeu o alvo qualificado pelo esquema. O teste de regressão falhou antes da correção e a suíte ampliada passou com 66 testes após a integração em `90100d16`. O erro genérico anterior impede afirmar uma causa única.

Na nova janela autorizada, o leitor confirmou Q0 v1 corrente, uma versão, nenhum recibo Q1, nenhuma sessão do escritor e nenhuma transação preparada. A conexão de leitura confirmou limites de 15 s por instrução e 2 s para bloqueio. O executor Django reutilizou a questão sintética e retornou `Q1_VERIFIED` em uma única chamada a `propose`, sem concorrência induzida.

Em outro processo, o leitor confirmou `Q1_AND_HISTORICAL_Q0_VERIFIED`. Havia exatamente um recibo por comando e duas versões. A v1 histórica estava encerrada. A v2 vigente, com validade em aberto, apontava diretamente para a v1 e preservava o texto original. Ao final, o leitor observou zero sessões do escritor e zero transações preparadas. A cópia temporária voltou à base canônica limpa com a identificação privada desativada.

### 18/12/2026 — A4.6-B concluída no Neon

O executor Django utilizou a mesma questão sintética de A, com base em `91c51b7d`. Antes das provas, `review` confirmou Q0 histórica e Q1 vigente. O leitor registrou em memória dois recibos e duas versões para comparação. A conferência ocorreu em transação somente leitura, com limites de 15 s por instrução e 2 s para bloqueio.

| Prova sequencial | Retorno do executor | Leitura independente após a prova |
| --- | --- | --- |
| Uma reapresentação do comando Q1 original | `Q1_VERIFIED` | Mesmos recibos e versões, sem nova transição. |
| Uma tentativa com a mesma chave e apenas a justificativa alterada | `Q1_CONFLICT_VERIFIED` | O conteúdo original permaneceu íntegro. |

Após cada prova, `review` retornou `Q1_AND_HISTORICAL_Q0_VERIFIED`. A comparação com a referência confirmou igualdade dos campos lidos dos recibos, das versões da entidade e dos textos da questão, inclusive identidades e vínculo v2 → v1. O leitor observou zero sessões do escritor e zero transações preparadas ao final. A cópia temporária voltou à base canônica limpa, com a identificação privada desativada.

### 18/12/2026 — A4.6-C concluída no Neon

**A primeira transição concorrente produziu uma única v2.** A e B usaram a mesma proposta e a mesma chave em dois processos Django. A questão de A4.6-A/B permaneceu fora da disputa.

Na primeira janela de C, o registro de uma nova Q0 não teve confirmação inequívoca na captura. As escritas pararam. Em outro processo, `review-q0` retornou `Q0_VERIFIED` e a leitura confirmou v1 vigente, um recibo Q0 e nenhum Q1. O registro não foi reenviado. A captura passou a distinguir código de retorno, marcador, saída adicional e erro. O motivo da primeira falha de confirmação permanece indeterminado.

Na janela seguinte, o leitor reconfirmou a mesma Q0. O observador identificou as sessões por `pg_backend_pid()`, pois os identificadores do driver divergiram. Dez consultas sem contenção levaram de 117 a 126 ms. O limite de espera por bloqueio permaneceu em 2 s.

| Momento | Evidência |
| --- | --- |
| Antes da disputa | A preparou a v2 e o recibo dentro da transação aberta. B estava pronto para disputar a chave. |
| Espera observada | Na mesma chave de solicitação, `pg_locks` mostrou a trava concedida a A e pendente para B. `pg_blocking_pids` confirmou A como bloqueador de B. Nenhum recibo Q1 estava visível ao leitor. |
| Confirmação de A | A supervisão liberou A para confirmar aos 120 ms. B alcançou a pausa antes da consulta do recibo aos 243 ms. Ambos os tempos partem do sinal de início de B e não medem a duração exata da trava ou do commit. |
| Recuperação por B | A retornou `Q1_VERIFIED` e encerrou normalmente. Após a devolução de Auth, B leu o recibo esperado, sem entrar no caminho de criação, e retornou `Q1_VERIFIED`. Ambos saíram com código zero. |
| Revisão em outro processo | `Q1_AND_HISTORICAL_Q0_VERIFIED`. Uma entidade, duas versões e exatamente um recibo por comando. A v1 estava encerrada, a v2 vigente sem data final apontava para a v1 e o texto original foi preservado. |

Ao final, o leitor observou zero sessões de escrita, de Auth ou de outros leitores do perfil, zero transações preparadas e nenhuma trava dos escritores ou da chave examinada. As conexões foram fechadas. Após a interrupção da sessão do navegador, o diretório temporário já estava ausente. Não foi possível confirmar a restauração manual da cópia privada. A identificação no código canônico permanece desativada.

**A4.6 encerrada para o cenário sintético.** Nenhuma janela aberta ou autorização reutilizável. Não repetir as provas. Q0 geral HARD HOLD, Q1 conectado HOLD, escrita HTTP bloqueada e E9 NO-GO. Ver [CP352](../../archive/handoffs/oes/OES_Continuidade_2026-12-18_CP352.md).

## Referência histórica — desenho integrado A4.4/A4.5

Preparação offline A4.4/A4.5 sob CP351. O ensaio reaproveita a composição Q0 demonstrada na M3-C, a composição Q1 do PR #54 e a matriz de privilégios do PR #53, cujo GRANT mínimo já consta no CP351. Os registros e identificadores M3-C ficam intocados.

### Proposta única de autorização operacional

Autorizar uma janela privada e supervisionada, com operador e responsável nomeados, para preflight somente leitura, um registro Q0 novo, duas propostas Q1 idênticas concorrentes para a mesma chave, uma prova de fingerprint divergente após confirmação e as consultas independentes de verificação e recuperação. A autorização deve identificar o commit experimental exato, o intervalo de tempo (inclusive reconciliação), o UUID v4 novo, o PK Django do preparador sintético, seu ator persistido e o destino aprovado `br-gentle-hall-b6jaxehf` / `oes_sandbox`. Os efeitos previstos no banco se limitam a uma nova questão, sua versão Q0 e seu recibo, mais uma versão Q1, o encerramento da versão Q0 e um recibo Q1. A autorização da janela não libera HTTP, Q1 geral, alteração de ACL ou qualquer registro M3-C.

- Em um artefato Git temporário e privado, substituir apenas `_APPROVED_FIXTURE = None` em `pf_i04_a44_trial.py` pela tupla `(str_canônica_do_uuid_v4, pk_django, ator_persistido)`. Revisar o diff e registrar o SHA desse commit. Usar checkout isolado e limpo, inclusive sem módulos não rastreados no caminho de importação. A linha permanece `None` no artefato canônico. Código, checkout, ambiente e admissão manual de fases ficam sob custódia do operador. A autorização não tem consumo durável e não é uma barreira contra código arbitrário no processo.
- Usar `config.settings_mb_oc1`, `OES_MB_OC1_RELEASE_MODE=HOLD` e exceção CSRF desativada, sem iniciar nenhum servidor HTTP. Os aliases são `default` (`oes_auth_trial_login`), `oes_q0_writer` (`oes_qprep_login`) e `oes_synthetic_reader` (`oes_pg_a4_reader`). O CLI carrega a conta Django por PK, exige a permissão funcional e confere `PreparerIdentity`; a autorização é da operação supervisionada e não demonstra login HTTP por senha. O CLI verifica a configuração antes de consultar Auth. O caminho transacional reutiliza as checagens de sessão e ACL antes da mutação.
- Com as identidades autorizadas, conferir somente os metadados operacionais pertinentes do [P2](OES_Q0_OPERATIONAL_CONTRACT_P2.md). Confirmar endpoint e banco, identidade efetiva, `search_path` do Auth, writer read-write, reader READ ONLY na instância primária e ACL efetiva do PR #53, inclusive os dois UPDATEs por coluna. Usar os verificadores existentes para writer/reader. Reaproveitar o postflight do CP351 como referência e parar diante de divergência, sem executar novo GRANT. Pelo reader, confirmar que a questão e os dois recibos derivados ainda não existem. O CLI deriva `PF-I04-A44-<uuid sem hífens>-Q`, `-R0` e `-R1` e fornece textos fictícios fixos.
- Confirmar capacidade disponível para dois writers simultâneos, pelo menos um reader e um Auth livre nas fases que o exigem, considerando `rolconnlimit`, limites globais/endpoint e outros clientes. Conferir `connect_timeout` do cliente, `statement_timeout` e `lock_timeout` efetivos e o orçamento para pausas considerando `idle_in_transaction_session_timeout` e, se suportado, `transaction_timeout`. Se houver somente um slot writer disponível, o ensaio concorrente é inviável nessa janela. Um único slot Auth é compatível sob a ordenação abaixo; se estiver ocupado por outro processo ou não puder ser devolvido e reutilizado, parar. Não alterar limites do servidor para obter um resultado.
- Confirmar responsável pela interrupção, prazo para D3, custódia de credenciais e procedimento P2 de incidente/recuperação. Preservar a branch de segurança preexistente. D3 observa os registros e recibos do ensaio; restauração eventual é outro procedimento, fora da autorização desta janela.

### Sequência de execução supervisionada

No diretório `applications/oes_web`, cada invocação usa `OES_PF_I04_A44_APPROVED_SHA` igual ao SHA experimental e `OES_PF_I04_A44_TRIAL` igual ao UUID canônico, com `--run-id <uuid> --user-id <pk> --actor <ator persistido>`. A entrada é `python -m scripts.pf_i04_a44_trial <fase>`. Nenhum segredo deve ir nos argumentos ou no registro de evidência.

1. Executar `register` uma vez. Exigir `Q0_VERIFIED` e evidência independente de Q0 versão 1 corrente e recibo, antes de admitir Q1.
2. Executar exatamente duas invocações `propose` em processos separados para a mesma chave Q1. Usar o depurador padrão do Python, sob supervisão, com o mesmo ponto de parada nas duas sessões, na entrada de `_Q0Transaction.find_receipt` para essa chave. Pausar A nesse ponto. A conexão Auth já foi devolvida e A adquiriu o advisory lock da solicitação e ainda não leu nem inseriu o recibo. Iniciar B durante a pausa. Confirmar por observação autorizada somente leitura que a chave segue sem recibo e que o PID writer de B espera pelo advisory lock de A. Usar metadados de locks e sessões sem registrar textos de consultas nem credenciais. Encerrar a consulta de observação antes do readback. A espera confirma também que B já passou pelo fechamento de Auth, que ocorre antes da abertura da transação writer. Se a espera não puder ser comprovada dentro dos limites autorizados, parar e marcar o caso inconclusivo. Retomar A dentro dos limites. Após o COMMIT de A, B adquire o lock e chega ao mesmo ponto de parada. A verificação pós-commit de A reabre Auth para conferir o ator. Aguardar A encerrar o processo e devolver Auth antes de retomar B, que também precisará desse slot na verificação pós-commit. A deve executar a transição e B deve obter replay. Não reiniciar uma sessão que falhe ou exceda o limite.
3. Executar `review` depois das duas conclusões. Exigir `Q1_AND_HISTORICAL_Q0_VERIFIED`. Registrar por leitura independente um recibo imutável de cada comando, uma versão 1 superseded, uma versão 2 corrente com `valid_to` nulo, vínculo direto entre UUIDs e texto original preservado. A chave Q1 deve apontar para o mesmo resultado nas duas invocações. Guardar evidência da espera e das cardinalidades, pois dois códigos de sucesso sozinhos não demonstram concorrência.
4. Executar `conflict` somente com Q1 já confirmada. O executor verifica o recibo original pelo reader antes de enviar a mesma chave com justificativa divergente. Exigir `Q1_CONFLICT_VERIFIED` e repetir apenas `review` para verificar que recibos e versões permanecem com as mesmas identidades e cardinalidades.

### Resultado incerto e encerramento

Uma falha ou a perda de resposta encerra novas admissões de escrita. Registrar fases e IDs, aguardar o encerramento das sessões e usar apenas `review` pelo reader para Q1. Se a incerteza ocorreu durante `register`, usar somente `review-q0`, que chama a recuperação independente Q0 pelo comando derivado deste UUID. As duas fases de recuperação usam Auth para validar identidade e apenas o reader para dados científicos. Q1 ausente ou inconsistente é inconclusivo. Timeout, desconexão ou resposta ausente não provam rollback. A existência de um recibo íntegro permite observar o resultado, mas não comprova que um processo recebeu a confirmação de COMMIT. A perda de confirmação é exercitada pelos fakes offline. Qualquer injeção real de falha exige uma hipótese e autorização próprias.

Encerrar os processos, confirmar a liberação dos slots, retirar as credenciais do ambiente do ensaio, remover a seleção de SHA/UUID e descartar o checkout experimental. Retomar apenas o artefato de fonte fechada. O modo Q0 segue HOLD durante toda a janela. Preservar os registros sintéticos e os recibos para verificação. Registrar operações efetivamente realizadas, resultados inconclusivos e estado final dos gates. A prova vinculada ao UUID não amplia a autorização do CP351 nem habilita Q1 conectado em geral.
