"""Dormant Q0 Django ORM repository implementation.

This module is deliberately uninstantiable until a distinct connected gate.
It is not a Django setting, a writer factory, or an application backend.
The ORM methods show the exact five canonical writes without an SQL adapter.
"""
from .models import (
    OesEntity, OesQuestion, OesEntityVersion,
    OesQuestionVersion, OesQuestionCommandReceipt,
)
from .question_preparation import PreparationConflict, PreparationHold, validate_propose_q1
from .question_uow_offline import Receipt
from .question_orm_transaction_offline import scoped_current_question, request_receipt, q1_version_transition


from contextlib import contextmanager
from contextvars import ContextVar
from dataclasses import dataclass


@dataclass
class _TrialScope:
    user: object
    command: object
    actor: str
    fingerprint: str
    active: bool = True
    binding: object = None
    transaction_used: bool = False
    observation: object = None
    conflict_before_insert: bool = False
    q1: bool = False


_trial_scope = ContextVar("q0_first_trial_scope", default=None)


def _require_first_trial_source_activation():
    # CP348 is closed. Neither its old env approval nor a private app profile
    # can authorize another reserved trial. The historical manifest is intact.
    raise PreparationHold("HOLD: CP348 writer retired")


@contextmanager
def _first_trial_scope(*, sha, user, command):
    """Only the reserved CLI enters here; not a general application factory.

    Python private state is not a sandbox against arbitrary in-process code.
    Administrative approval alone cannot establish the internal CLI context.
    """
    _require_first_trial_source_activation()
    import os
    from scripts import q0_general_first_commit as trial
    from .question_preparation import command_fingerprint
    if (_trial_scope.get() is not None
            or trial.checked_out_sha() != sha
            or trial.check_boundary(os.environ, sha) != trial.COMMIT):
        raise PreparationHold("HOLD: invalid trial issuance context")
    trial.check_profile(trial.COMMIT, os.environ)
    actor = trial._validate_reserved_user(user)
    if command != trial.reserved_command():
        raise PreparationHold("HOLD: trial manifest mismatch")
    scope = _TrialScope(user, command, actor, command_fingerprint(command))
    token = _trial_scope.set(scope)
    try:
        yield
    finally:
        scope.active = False
        scope.binding = None
        _trial_scope.reset(token)


def _require_q0_application_write_activation():
    """Require the private application's explicit release, never a caller token."""
    from config.mb_oc1 import require_mb_oc1
    require_mb_oc1()


@contextmanager
def _application_q0_scope(*, user, command):
    from .preparation_auth import require_question_preparer
    from .question_preparation import validate_register_q0, command_fingerprint
    from preparer_identity.resolver import persisted_preparer_actor_id
    require_question_preparer(user)
    validate_register_q0(command)
    from scripts import pf_i04_a44_trial as trial
    trial_actor = None
    if trial._window.get() is not None:
        trial_actor = trial._require_operation(user=user, command=command, operation="q0-write")
    else:
        _require_q0_application_write_activation()
    if _trial_scope.get() is not None:
        raise PreparationHold("HOLD: nested Q0 application scope")
    actor = persisted_preparer_actor_id(user)
    if trial_actor is not None and actor != trial_actor:
        raise PreparationHold("HOLD: Q0 trial actor mismatch")
    scope = _TrialScope(user, command, actor, command_fingerprint(command))
    token = _trial_scope.set(scope)
    try:
        yield scope
    finally:
        scope.active = False
        scope.binding = None
        _trial_scope.reset(token)


_q1_trial = ContextVar("q1_supervised_trial", default=None)


def _require_q1_trial_release():
    from scripts.pf_i04_a44_trial import _require_window
    _require_window()


@contextmanager
def _supervised_q1_trial(*, user, command, actor, write):
    _require_q1_trial_release()
    from scripts.pf_i04_a44_trial import _require_operation
    expected_actor = _require_operation(user=user, command=command,
                                        operation="q1-write" if write else "q1-read")
    if expected_actor != actor:
        raise PreparationHold("HOLD: Q1 trial actor mismatch")
    if _q1_trial.get() is not None:
        raise PreparationHold("HOLD: nested Q1 supervised trial")
    token = _q1_trial.set((user, command, actor, write))
    try:
        yield
    finally:
        _q1_trial.reset(token)


def _require_q1_source_activation(*, user, command, write=False):
    _require_q1_trial_release()
    context = _q1_trial.get()
    if (context is None or context[0] is not user or context[1] != command
            or (write and context[3] is not True)):
        raise PreparationHold("HOLD: Q1 supervised trial context required")
    return context[2]


@contextmanager
def _application_q1_scope(*, user, command):
    trial_actor = _require_q1_source_activation(user=user, command=command, write=True)
    from .preparation_auth import require_question_preparer
    from .question_preparation import command_fingerprint
    from preparer_identity.resolver import persisted_preparer_actor_id
    require_question_preparer(user)
    validate_propose_q1(command)
    if _trial_scope.get() is not None:
        raise PreparationHold("HOLD: nested Q1 application scope")
    actor = persisted_preparer_actor_id(user)
    if actor != trial_actor:
        raise PreparationHold("HOLD: Q1 trial actor mismatch")
    scope = _TrialScope(user, command, actor, command_fingerprint(command), q1=True)
    token = _trial_scope.set(scope)
    try:
        yield scope
    finally:
        scope.active = False
        scope.binding = None
        _trial_scope.reset(token)


def _expected_scope_receipt(scope):
    from .question_orm_q0_evidence_dormant import _expected_receipt
    if scope.q1:
        command = scope.command
        return Receipt(scope.actor, command.request_id, scope.fingerprint,
                       command.question_id, command.expected_version + 1,
                       "PROPOSE_Q1", command.justification)
    return _expected_receipt(scope.command, scope.actor)



def _require_restricted_q0_construction(*, user=None, command=None):
    scope = _trial_scope.get()
    if type(scope) is not _TrialScope or not scope.active:
        raise PreparationHold("HOLD: Django ORM writer gate G2 restricted construction not authorized")
    if user is not None or command is not None:
        from preparer_identity.resolver import persisted_preparer_actor_id
        from .preparation_auth import require_question_preparer
        from .question_preparation import command_fingerprint
        require_question_preparer(user)
        if (user is not scope.user or command != scope.command
                or persisted_preparer_actor_id(user) != scope.actor
                or command_fingerprint(command) != scope.fingerprint):
            raise PreparationHold("HOLD: trial command identity mismatch")
    return scope


@contextmanager
def _bind_trial_transaction(writer, trace):
    # No scope is created here. Existing offline D1 tests replace construction.
    scope = _trial_scope.get()
    if scope is None:
        yield
        return
    _require_restricted_q0_construction()
    if (trace.expected != _expected_scope_receipt(scope)
            or trace.atomic_entered is not True
            or scope.transaction_used or scope.binding is not None or not trace.xid or not trace.writer_privileges
            or trace.writer_identity != ("oes_qprep_login", "oes_sandbox", "off")
            or not writer.in_atomic_block or writer.get_autocommit()
            or not writer.atomic_blocks or writer.connection is None or writer.closed_in_transaction is True or writer.needs_rollback is True):
        raise PreparationHold("HOLD: trial transaction not preflighted")
    scope.transaction_used = True
    # Django has no public transaction-generation token. Keep this one
    # guarded internal identity: a replacement atomic on the same connection
    # must not inherit the binding. Native atomic forbids commit/rollback within it.
    scope.binding = (writer, writer.connection, writer.atomic_blocks[-1], trace, trace.xid)
    try:
        yield
    finally:
        scope.binding = None


def _check_trial_binding(writer, expected=None):
    scope = _require_restricted_q0_construction()
    binding = scope.binding
    if (binding is None or (expected is not None and binding is not expected)
            or writer is not binding[0] or writer.connection is not binding[1]
            or not writer.atomic_blocks or writer.atomic_blocks[-1] is not binding[2]
            or not writer.in_atomic_block or writer.get_autocommit()
            or writer.closed_in_transaction is True or writer.needs_rollback is True
            or binding[3].xid != binding[4]
            or binding[3].expected != _expected_scope_receipt(scope)):
        raise PreparationHold("HOLD: trial transaction binding mismatch")
    return binding


class DjangoQ0Repository:
    """Concrete ORM mapping; all entry points remain fail-closed."""

    def __init__(self, *, alias=None, _writer=None):
        if _writer is None:
            # General construction remains unconditionally blocked, even after
            # a future separate activation of the restricted source path.
            raise PreparationHold("HOLD: Django ORM writer gate G2 not authorized")
        _require_restricted_q0_construction()
        # Normal Python construction of THIS repository; no __new__, subclass,
        # attribute assignment by an executor or alternate ORM implementation.
        from django.db import connections
        if (type(self) is not DjangoQ0Repository
                or alias != "oes_q0_writer" or _writer.alias != alias
                or _writer is not connections[alias]
                or _writer.vendor != "postgresql" or _writer.in_atomic_block is not True
                or _writer.get_autocommit() is not False):
            raise PreparationHold("HOLD: restricted Q0 writer boundary invalid")
        self.alias = alias
        self._trial_binding = _check_trial_binding(_writer)

    @classmethod
    def _from_preflighted_writer(cls, *, writer):
        """Internal D1 construction inside its validated atomic, still SOURCE HOLD.

        A connection is context, never sufficient operational authorization.
        General aliases, caller factories and alternate repository types rejected.
        """
        _require_restricted_q0_construction()
        if cls is not DjangoQ0Repository:
            raise PreparationHold("HOLD: canonical Q0 repository required")
        return cls(alias="oes_q0_writer", _writer=writer)

    def insert_entity(self, entity_uuid, question_id, actor_id):
        from django.db import connections
        _check_trial_binding(connections[self.alias], self._trial_binding)
        return OesEntity.objects.using(self.alias).create(
            entity_uuid=entity_uuid, oes_id=question_id,
            entity_type="Question", created_by=actor_id,
        )

    def insert_question(self, entity_uuid, actor_id):
        from django.db import connections
        _check_trial_binding(connections[self.alias], self._trial_binding)
        return OesQuestion.objects.using(self.alias).create(
            entity_uuid=entity_uuid, responsible_actor_id=actor_id,
        )

    def insert_entity_version(self, version_uuid, entity_uuid, actor_id):
        from django.db import connections
        _check_trial_binding(connections[self.alias], self._trial_binding)
        return OesEntityVersion.objects.using(self.alias).create(
            version_uuid=version_uuid, entity_uuid=entity_uuid, version_no=1,
            version_status="current", created_by=actor_id,
            change_type="initial",
        )

    def insert_question_version(self, version_uuid, entity_uuid, original_text):
        from django.db import connections
        _check_trial_binding(connections[self.alias], self._trial_binding)
        return OesQuestionVersion.objects.using(self.alias).create(
            version_uuid=version_uuid, entity_uuid=entity_uuid,
            original_text=original_text, normalized_text=None,
            preparation_stage="q0_draft",
        )

    def propose_q1(self, command, actor_id, next_uuid):
        from django.db import connections
        from django.db.models import Exists, OuterRef
        from django.db.models.functions import Now

        scope = _require_restricted_q0_construction()
        if not scope.q1 or scope.command != command or scope.actor != actor_id:
            raise PreparationHold("HOLD: Q1 scope mismatch")
        _check_trial_binding(connections[self.alias], self._trial_binding)
        draft = OesQuestionVersion.objects.filter(
            entity_uuid=OuterRef("entity_uuid"), version_uuid=OuterRef("version_uuid"),
            original_text=command.original_text, preparation_stage="q0_draft",
            normalized_text__isnull=True,
        )
        # Only entity_version is in the outer FROM. PostgreSQL rejects a
        # schema-qualified table name in FOR UPDATE OF.
        prior = (
            scoped_current_question(question_id=command.question_id, actor_id=actor_id)
            .using(self.alias)
            .filter(Exists(draft), version_no=command.expected_version)
            .select_for_update()
            .values("entity_uuid", "version_uuid")
            .first()
        )
        if prior is None:
            raise PreparationConflict("HOLD: stale, incompatible or inaccessible Q0")
        entity_uuid, previous_uuid = prior["entity_uuid"], prior["version_uuid"]
        updated = q1_version_transition(version_uuid=previous_uuid, entity_uuid=entity_uuid,
                                        expected_version=command.expected_version).using(self.alias).update(
            version_status="superseded", valid_to=Now())
        if updated != 1:
            raise PreparationConflict("HOLD: Q1 version update conflict")
        OesEntityVersion.objects.using(self.alias).create(
            version_uuid=next_uuid, entity_uuid=entity_uuid,
            version_no=command.expected_version + 1, version_status="current",
            supersedes_version_uuid=previous_uuid, created_by=actor_id,
            change_type="normalization_proposed",
        )
        OesQuestionVersion.objects.using(self.alias).create(
            version_uuid=next_uuid, entity_uuid=entity_uuid,
            original_text=command.original_text, normalized_text=command.normalized_text,
            preparation_stage="q1_proposed",
        )
        return entity_uuid

    def insert_receipt(self, receipt, entity_uuid, version_uuid):
        from django.db import connections
        _check_trial_binding(connections[self.alias], self._trial_binding)
        return OesQuestionCommandReceipt.objects.using(self.alias).create(
            actor_id=receipt.actor_id, request_id=receipt.request_id,
            fingerprint_sha256=receipt.fingerprint,
            question_entity_uuid=entity_uuid, question_id=receipt.question_id,
            resulting_version_uuid=version_uuid,
            resulting_version_no=receipt.version,
            command_kind=receipt.command_kind,
            justification=receipt.justification,
        )

    def _advisory_lock(self, identity):
        from django.db import connections
        _check_trial_binding(connections[self.alias], self._trial_binding)
        # Requires an authorized single PostgreSQL transaction and alias.
        # No factory or connection is exposed by this dormant class.
        from django.db import connections
        with connections[self.alias].cursor() as cursor:
            cursor.execute(
                "SELECT pg_advisory_xact_lock(hashtextextended(%s, 0))",
                [identity],
            )

    def lock_request(self, actor_id, request_id):
        if not actor_id or not request_id:
            raise PreparationHold("HOLD: invalid request lock identity")
        identity = f"{len(actor_id)}:{actor_id}:{len(request_id)}:{request_id}"
        self._advisory_lock(identity)

    def lock_question(self, question_id):
        if not isinstance(question_id, str) or not question_id:
            raise PreparationHold("HOLD: invalid question identity")
        self._advisory_lock("oes:question:" + question_id)

    def find_receipt(self, actor_id, request_id):
        record = request_receipt(actor_id=actor_id, request_id=request_id).using(
            self.alias).first()
        if record is None:
            return None
        if (record.actor_id != actor_id or record.request_id != request_id
                or not isinstance(record.fingerprint_sha256, str)
                or len(record.fingerprint_sha256) != 64
                or any(ch not in "0123456789abcdef" for ch in record.fingerprint_sha256)):
            raise PreparationHold("HOLD: invalid receipt")
        return Receipt(record.actor_id, record.request_id,
                       record.fingerprint_sha256, record.question_id,
                       record.resulting_version_no, record.command_kind,
                       record.justification)

    def current_question(self, question_id, actor_id):
        # Lock question before this method; never FOR UPDATE on question.
        versions = scoped_current_question(
            question_id=question_id, actor_id=actor_id).using(self.alias)
        record = versions.values("version_no", "q0_original_text").first()
        if record is None:
            return None
        if (type(record["version_no"]) is not int or record["version_no"] < 1
                or not isinstance(record["q0_original_text"], str)
                or not record["q0_original_text"]):
            raise PreparationHold("HOLD: malformed current question")
        return {"version": record["version_no"],
                "original_text": record["q0_original_text"]}

    def can_access_question(self, question_id, actor_id):
        return OesQuestion.objects.using(self.alias).filter(
            entity_uuid__in=OesEntity.objects.using(self.alias).filter(
                oes_id=question_id, entity_type="Question").values("entity_uuid"),
            responsible_actor_id=actor_id,
        ).exists()
