"""The authenticated demo is a projection, never a submission."""
from dataclasses import replace
from unittest.mock import Mock, patch

from django.http import Http404
from django.test import RequestFactory, SimpleTestCase
from django.urls import reverse

from evidence import q2_preview
from evidence.views import q2_routing


class Q2PreviewTests(SimpleTestCase):
    def setUp(self):
        self.user = Mock(is_authenticated=True, is_active=True, is_staff=False, is_superuser=False)
        self.user.has_perm.return_value = True
        self.factory = RequestFactory()
        self.url = reverse("q2-routing")
        identity = patch("preparer_identity.resolver.persisted_preparer_actor_id", return_value="private-actor")
        self.identity = identity.start()
        self.addCleanup(identity.stop)

    def get(self, query="previa=conferida"):
        request = self.factory.get(self.url + "?" + query)
        request.user = self.user
        return q2_routing(request)

    def test_form_remains_disabled_and_links_to_read_only_demo(self):
        response = self.get("")
        self.assertContains(response, "?previa=conferida")
        self.assertContains(response, "disabled")
        self.assertNotContains(response, "PROPOSED_OFFLINE_ONLY")

    def test_server_example_renders_complete_path_without_adapter_or_form(self):
        with patch("evidence.forms.prepare_q2_routing", side_effect=AssertionError), \
                patch("evidence.question_uow_offline.OfflineQuestionUnitOfWork.execute", side_effect=AssertionError):
            response = self.get()
        self.identity.assert_called_once_with(self.user)
        for text in (q2_preview.COMMAND.original_text, q2_preview.COMMAND.normalized_text,
                     "Versão 2", "24 horas", "Comparecimento à consulta agendada",
                     "INT", "N2", "M1", "PROPOSED_OFFLINE_ONLY", "NOT_DECIDED",
                     "NOT_PERFORMED", "NOT_OPENED", "BLOCKED"):
            self.assertContains(response, text)
        self.assertContains(response, 'aria-current="page"', count=1)
        for hidden in ("<form", "private-actor", q2_preview.REFERENCE.fingerprint, "OFFLINE_Q1_RECEIPT_VERIFIED"):
            self.assertNotContains(response, hidden)

    def test_negative_examples_are_illustrations_without_proposal_markup(self):
        with patch("evidence.q2_preview.example_proposal", side_effect=AssertionError):
            for key in ("versao", "texto", "acesso", "desfecho"):
                with self.subTest(key=key):
                    response = self.get("previa=" + key)
                    self.assertContains(response, q2_preview.SCENARIOS[key][1])
                    for hidden in ("PROPOSED_OFFLINE_ONLY", "<form", "SMS", "q2-proposal"):
                        self.assertNotContains(response, hidden)

    def test_real_denial_precedes_simulated_scenarios(self):
        self.user.has_perm.return_value = False
        for key in q2_preview.SCENARIOS:
            response = self.get("previa=" + key)
            self.assertNotContains(response, "SMS", status_code=403)
            self.assertNotContains(response, "?previa=", status_code=403)
        self.identity.assert_not_called()

    def test_unavailable_identity_fails_closed(self):
        self.identity.side_effect = RuntimeError("private-error")
        response = self.get()
        for hidden in ("private-error", "SMS", "?previa="):
            self.assertNotContains(response, hidden, status_code=503)

    def test_incompatible_reference_never_displays_proposal(self):
        for edit in ({"version": 3}, {"fingerprint": "0" * 64}):
            with patch.object(q2_preview, "REFERENCE", replace(q2_preview.REFERENCE, **edit)):
                response = self.get()
                self.assertNotContains(response, "SMS", status_code=503)
                self.assertNotContains(response, "PROPOSED_OFFLINE_ONLY", status_code=503)

    def test_preview_accepts_only_one_known_selector(self):
        for query in ("previa=", "previa=other", "previa=texto&previa=conferida",
                      "previa=conferida&actor=other", "previa=conferida&question_id=other"):
            with self.subTest(query=query), self.assertRaises(Http404):
                self.get(query)

    def test_preview_cannot_enable_submission(self):
        request = self.factory.post(self.url + "?previa=conferida")
        self.assertEqual(q2_routing(request).status_code, 423)
        self.identity.assert_not_called()
