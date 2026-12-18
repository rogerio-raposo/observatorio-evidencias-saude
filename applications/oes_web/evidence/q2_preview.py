"""Fixed examples for authorized preparers. No submissions or scientific reads."""
from .pf_i03_q1_offline import _present_q1_receipt
from .pf_i03_q2_routing_offline import Q2RoutingProposal, present_q2_routing_proposal
from .question_preparation import QuestionCommand
from .question_uow_offline import Receipt

SCENARIOS = {
    "conferida": ("Q1 conferida", ""),
    "versao": ("Versão divergente", "A versão solicitada é 3. O recibo do exemplo corresponde à versão 2."),
    "texto": ("Texto divergente", "O texto normalizado difere da referência Q1. Confira a versão original."),
    "acesso": ("Sem permissão", "O perfil simulado não tem permissão para preparar questões."),
    "desfecho": ("Sem desfecho", "Indique pelo menos um desfecho para completar a proposta."),
}

# Independent synthetic reference for the demo. Never bind this to a real user.
REFERENCE = Receipt(
    actor_id="demo", request_id="demo-r1",
    fingerprint="63badc376500302c875981076329d501cd9bf7535673cf13a398056d88786eae",
    question_id="OES-SYNTH-Q0-DEMO", version=2, command_kind="PROPOSE_Q1",
    justification="Definir população, intervenção, comparador e desfecho.",
)
COMMAND = QuestionCommand(
    request_id="demo-r1", question_id="OES-SYNTH-Q0-DEMO", expected_version=1,
    original_text="Lembretes ajudam as pessoas a comparecer às consultas?",
    normalized_text="Em adultos com consulta agendada, um lembrete por SMS aumenta o comparecimento em relação à ausência de lembrete?",
    justification="Definir população, intervenção, comparador e desfecho.",
)


def example_proposal(user):
    reference = _present_q1_receipt(COMMAND, REFERENCE)
    proposal = Q2RoutingProposal(
        question_id=COMMAND.question_id, q1_version=2,
        operational_question=(
            "Em adultos com consulta ambulatorial agendada, qual é a diferença na proporção "
            "de comparecimento entre receber um SMS 24 horas antes e não receber lembrete?"
        ),
        population="Adultos com consulta ambulatorial agendada",
        exposure_or_intervention="Um SMS 24 horas antes da consulta",
        comparator="Sem lembrete", outcomes=("Comparecimento à consulta agendada",),
        methodological_class="INT", depth="N2", maintenance="M1",
        routing_justification="Comparar uma intervenção com a rotina sem lembrete. N2 e M1 são escolhas ilustrativas.",
    )
    return present_q2_routing_proposal(user=user, q1_readback=reference, proposal=proposal)
