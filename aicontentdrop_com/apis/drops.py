from __future__ import annotations

from uuid import UUID, uuid4

from ..auth import AsyncAuthSchemes, AuthSchemes
from ..core import (
    ApiResult,
    AsyncFileInput,
    AsyncRawClient,
    AsyncRequestOptionsOrDict,
    FileInput,
    RawClient,
    RequestOptionsOrDict,
    RFC3339DateTime,
    SecuredRawResponse,
    async_json_decoder,
    file_part,
    json_body,
    json_decoder,
    multipart_body,
    param,
    unwrap,
)
from ..errors.act_on_drop_artifact_error import ActOnDropArtifactErrorBody, act_on_drop_artifact_error_mapper
from ..errors.analyze_reference_error import AnalyzeReferenceErrorBody, analyze_reference_error_mapper
from ..errors.answer_drop_error import AnswerDropErrorBody, answer_drop_error_mapper
from ..errors.approve_drop_spend_error import ApproveDropSpendErrorBody, approve_drop_spend_error_mapper
from ..errors.ask_drop_error import AskDropErrorBody, ask_drop_error_mapper
from ..errors.create_reference_error import CreateReferenceErrorBody, create_reference_error_mapper
from ..errors.delete_drop_error import DeleteDropErrorBody, delete_drop_error_mapper
from ..errors.get_drop_error import GetDropErrorBody, get_drop_error_mapper
from ..errors.get_reference_error import GetReferenceErrorBody, get_reference_error_mapper
from ..errors.interject_drop_error import InterjectDropErrorBody, interject_drop_error_mapper
from ..errors.list_drops_error import ListDropsErrorBody, list_drops_error_mapper
from ..errors.list_lanes_error import ListLanesErrorBody, list_lanes_error_mapper
from ..errors.propose_drop_error import ProposeDropErrorBody, propose_drop_error_mapper
from ..errors.set_reference_class_error import SetReferenceClassErrorBody, set_reference_class_error_mapper
from ..errors.share_drop_error import ShareDropErrorBody, share_drop_error_mapper
from ..errors.start_drop_error import StartDropErrorBody, start_drop_error_mapper
from ..errors.stop_drop_error import StopDropErrorBody, stop_drop_error_mapper
from ..errors.unshare_drop_error import UnshareDropErrorBody, unshare_drop_error_mapper
from ..errors.update_drop_error import UpdateDropErrorBody, update_drop_error_mapper
from ..models.drop_action_taken import DropActionTaken
from ..models.drop_approved import DropApproved
from ..models.drop_deleted import DropDeleted
from ..models.drop_detail import DropDetail
from ..models.drop_lanes import DropLanes
from ..models.drop_list import DropList
from ..models.drop_proposal import DropProposal
from ..models.drop_run_envelope import DropRunEnvelope
from ..models.drop_share import DropShare
from ..models.drop_turn import DropTurn
from ..models.reference_read import ReferenceRead
from ..models.reference_ready import ReferenceReady
from ..models.v1_engine_chat_request import V1EngineChatRequest, V1EngineChatRequestDict
from ..models.v1_engine_runs_actions_request import V1EngineRunsActionsRequest, V1EngineRunsActionsRequestDict
from ..models.v1_engine_runs_answer_request import V1EngineRunsAnswerRequest, V1EngineRunsAnswerRequestDict
from ..models.v1_engine_runs_approve_request import V1EngineRunsApproveRequest, V1EngineRunsApproveRequestDict
from ..models.v1_engine_runs_interject_request import V1EngineRunsInterjectRequest, V1EngineRunsInterjectRequestDict
from ..models.v1_engine_runs_propose_request import V1EngineRunsProposeRequest, V1EngineRunsProposeRequestDict
from ..models.v1_engine_runs_reference_class_request import (
    V1EngineRunsReferenceClassRequest,
    V1EngineRunsReferenceClassRequestDict,
)
from ..models.v1_engine_runs_request import V1EngineRunsRequest, V1EngineRunsRequestDict
from ..models.v1_engine_runs_request_update_drop import V1EngineRunsRequestUpdateDrop, V1EngineRunsRequestUpdateDropDict
from ..server.server import Server


class Drops:
    def __init__(self, client: RawClient, server: Server, auth: AuthSchemes) -> None:
        self._with_raw_response = DropsWithRawResponse(client, server, auth)

    def act_on_drop_artifact(
        self,
        id_: UUID,
        action_id: str,
        body: V1EngineRunsActionsRequest | V1EngineRunsActionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DropActionTaken:
        """Run one of the actions an artifact offers in its ``actions`` list on GET /v1/engine/runs/{id}: for example a
        ``try-model-…`` action, which makes a finished piece again on another model. Name the artifact; the action is
        worked out again from the drop as it is now, so one the drop no longer offers is refused with 409
        ``ACTION_UNAVAILABLE``. Nothing here charges by itself: a step that costs credits is priced first and waits for
        POST /v1/engine/runs/{id}/approve like every other step.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            action_id: The ``id`` of one entry in the artifact's ``actions`` list.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The action was taken: the drop, the step it added, and the action as it was offered.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``INSUFFICIENT_SCOPE``: this request could release a charge and the
                API key does not carry the ``generations:create`` scope. An approval always can, and so does setting a
                drop to go ahead on its own; on a drop that already goes ahead on its own within a credit limit, so can
                a message, an answer, a line, an action or a new limit. Nothing was changed or charged. No drop,
                reference or artifact with that id on this account — or the whole surface is absent, which is what an
                account that is not enabled for drops sees. Drops are available to accounts enabled for them; on every
                other account every path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an
                unlisted caller cannot tell an enabled surface from an absent one. On an enabled account the engine
                answers in its own envelope: ``NOT_FOUND`` (an id that does not exist or is not yours),
                ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board that is not yours, before any drop was
                created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact the drop does not hold). The drop is
                not in a state that allows this. ``code`` says which: ``RUN_BUSY`` (it is working on the last message),
                ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this request was on its way, so nothing was
                started), ``REVISION_CONFLICT`` (it changed while your request was in flight — read it again and
                repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step has no priced quote yet),
                ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released), ``QUOTE_MISMATCH`` (the step was priced
                again while the approval was on its way: answer the newer quote), ``KEPT_PRICE_LAPSED`` (too late to
                retry that step safely; if its first try finished, its result appears on the drop),
                ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for the current list),
                ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(
            self._with_raw_response.act_on_drop_artifact(id_, action_id, body, request_options=request_options)
        )

    def analyze_reference(
        self,
        file: FileInput,
        *,
        x_acd_reference_wait_ms: int | None = 55000,
        rights: str | None = None,
        context: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReferenceReady:
        """Read an image or a clip the caller has the rights to into words: a summary, the shots, the cast, the look,
        any lines, and a reference class with a confidence. Send the file as multipart ``file``, or JSON with a public
        https ``url``; a video needs ``rights``. Costs no credits; each account has a daily number of reference reads,
        and a 429 ``analysis_cap`` says when they start again. The media is never returned and never linked: it is held
        privately for this account while it is read, the file itself is deleted once it is read, and only the words are
        kept; GET /v1/engine/references/{id} reads them back. A file whose reading failed is held for the one free
        re-read a drop's own step may make, then deleted. An image, or a clip of up to 30 seconds, is read while the
        request waits (up to 55 seconds, or the ``X-ACD-Reference-Wait-Ms`` the caller sent) and answered 200 with the
        words; a reading that outlasts the wait is answered 202 ``analyzing`` and finishes on its own. A clip longer
        than 30 seconds is stored, answered 202 ``analyzing`` at once, and read in the background: GET
        /v1/engine/references/{id} reaches ``ready``, or ``failed`` with ``error_message``, by itself. A drop started
        from it in the meantime waits for that reading as its first step, and reads the clip itself if the background
        reading was lost; either way the day's read is the one this call took. The day's read is taken only when its
        reading starts, after the file is checked and stored: every refusal before that point (a gate, a 400, 413 or
        415, a clip refused at its probe, a 503) uses none of the day's reads. To make something from it, send the first
        message to POST /v1/engine/chat with ``brief.reference`` set to ``{"kind": "upload", "url": }``. POST
        /v1/engine/references is the same call. Four gates answer before any of the body is read, in this order: 403
        ``vision_unavailable`` (reading references is not open on this account), 429 ``analysis_cap`` (no reads left
        today; looked at, not taken), 503 ``reference_busy`` with ``Retry-After`` (every intake place is taken), and 403
        ``insufficient_scope`` (an API key without ``canvas:write``, because a reference is stored on the account). Then
        the first bytes of a file or a link's body are checked against the type it was sent as, and a mismatch is 415
        ``unsupported_type``.

        Args:
            file: The image (JPEG, PNG or WebP, up to 20 MB) or clip (MP4, MOV or WebM, up to 200 MB). One file.
            x_acd_reference_wait_ms: How long to hold the request for the reading of an image or a clip of up to 30
                seconds, in milliseconds. Clamped to 5000-55000; without it the request waits up to 55000. When the wait
                ends first the answer is 202 ``analyzing`` and the reading finishes on its own. A clip longer than 30
                seconds is answered 202 at once, whatever this says.
            rights: The rights declaration as JSON text, ``{"basis": "own_work", "confirmed": true}``, where ``basis``
                is ``own_work``, ``licensed`` or ``permission``. Required for a video.
            context: Optional: the caller's own words about the reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Stored and read: the words, the class and its confidence.

        Raises:
            ApiError: Refused before anything was stored: ``rights_required`` (a video needs ``rights``),
                ``bad_request`` (neither a file nor a JSON ``url``), ``bad_upload`` (the multipart body could not be
                read: send one file in ``file``), ``bad_url`` (not a public https address), or ``fetch_failed`` (the
                address could not be downloaded). Or ``reference_unreadable``: the clip could not be probed as a video
                or runs longer than 3 minutes (refused before it is stored, and not counted), or it was stored but could
                not be read into words (counted, since its reading started). ``X-Sandbox: true`` is refused in the
                engine's envelope with ``SANDBOX_UNSUPPORTED``. Missing, malformed, revoked, or budget-exhausted API key
                Refused before any of the body is read. ``vision_unavailable``: reading references is not open on this
                account yet; ``features.reference_intake`` on GET /v1/engine/lanes says so ahead of time. Or
                ``insufficient_scope`` (with ``code: INSUFFICIENT_SCOPE``): an API key needs the ``canvas:write`` scope
                to store a reference on the account; a signed-in session and an OAuth token carry it. Nothing was
                stored, read or counted. No drop, reference or artifact with that id on this account — or the whole
                surface is absent, which is what an account that is not enabled for drops sees. Drops are available to
                accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). ``upload_timeout``: the file did not finish arriving within the upload deadline
                (about 3 minutes from its first byte), so nothing was stored or counted; send it again on a faster
                connection, or send a public https link instead. ``too_large``: an image is at most 20 MB and a clip at
                most 200 MB. ``unsupported_type``: a reference is a JPEG, PNG or WebP image, or an MP4, MOV or WebM
                clip, and its contents must be that type: a file whose first bytes do not match the type it was sent as
                is refused the same way. Nothing was stored or counted. Either ``analysis_cap``: this account's
                reference reads for the day are used up, nothing was stored or read, and ``reset_at`` says when they
                start again. It is answered before any of the body is read. Or ``reference_busy``: this account is
                already sending a reference (one at a time), so nothing was stored or counted; wait for it to finish and
                send this one again. Or the request rate limit, with ``Retry-After``. Unexpected failure on our side, in
                the engine's own envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is
                ``TURN_FAILED``, with the drop's ``run_id``; read that drop before sending the message again. Retry
                once; nothing was charged. ``reference_busy``: every place for taking or reading a reference is in use
                right now, so nothing was stored or counted; wait for ``Retry-After`` and send it again. Or
                ``reference_storage_unavailable``: references cannot be stored right now, so nothing was kept; try again
                a little later. Or ``reference_unreadable``: reading is unavailable right now. ``error`` is
                ``V1EngineAnalyzeResponse | Error | ReferenceErrorModel | DropNotFound |
                V1EngineAnalyzeResponseAnalyzeReference | DropError | RawError``."""
        return unwrap(
            self._with_raw_response.analyze_reference(
                file,
                x_acd_reference_wait_ms=x_acd_reference_wait_ms,
                rights=rights,
                context=context,
                request_options=request_options,
            ),
        )

    def answer_drop(
        self,
        id_: UUID,
        body: V1EngineRunsAnswerRequest | V1EngineRunsAnswerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DropRunEnvelope:
        """Answer the short questions a drop asked before it can plan, keyed by the question ids it gave. The answers
        are folded into the brief and the turn continues in the background, so this returns as soon as the drop has
        taken them rather than holding the request open; read the drop again, or attach to its stream, for what happens
        next.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The answers were taken and the drop is working again.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``INSUFFICIENT_SCOPE``: this request could release a charge and the
                API key does not carry the ``generations:create`` scope. An approval always can, and so does setting a
                drop to go ahead on its own; on a drop that already goes ahead on its own within a credit limit, so can
                a message, an answer, a line, an action or a new limit. Nothing was changed or charged. No drop,
                reference or artifact with that id on this account — or the whole surface is absent, which is what an
                account that is not enabled for drops sees. Drops are available to accounts enabled for them; on every
                other account every path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an
                unlisted caller cannot tell an enabled surface from an absent one. On an enabled account the engine
                answers in its own envelope: ``NOT_FOUND`` (an id that does not exist or is not yours),
                ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board that is not yours, before any drop was
                created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact the drop does not hold). The drop is
                not in a state that allows this. ``code`` says which: ``RUN_BUSY`` (it is working on the last message),
                ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this request was on its way, so nothing was
                started), ``REVISION_CONFLICT`` (it changed while your request was in flight — read it again and
                repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step has no priced quote yet),
                ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released), ``QUOTE_MISMATCH`` (the step was priced
                again while the approval was on its way: answer the newer quote), ``KEPT_PRICE_LAPSED`` (too late to
                retry that step safely; if its first try finished, its result appears on the drop),
                ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for the current list),
                ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.answer_drop(id_, body, request_options=request_options))

    def approve_drop_spend(
        self,
        id_: UUID,
        body: V1EngineRunsApproveRequest | V1EngineRunsApproveRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DropApproved:
        """Answer the decision a drop is waiting on. This is the ONLY endpoint that lets a drop charge credits: pass the
        ``task_id`` and ``quote_id`` exactly as the drop gives them in ``pending_approval``, with decision ``approve``
        to let that one step run or ``decline`` to cancel it. The quote fixes the credit ceiling, credits are charged
        only if the step succeeds, and approving the same quote twice does nothing the second time. A quote that is not
        the one on the step is refused, and so is one whose price has lapsed — in that case nothing is released and the
        engine prices the step again by itself, so read the drop for the new ``quote_id``. Approving needs an API key
        with the ``generations:create`` scope.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The decision was recorded. On approve the step runs in the background; on decline it is cancelled and
            nothing is charged.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``INSUFFICIENT_SCOPE``: this request could release a charge and the
                API key does not carry the ``generations:create`` scope. An approval always can, and so does setting a
                drop to go ahead on its own; on a drop that already goes ahead on its own within a credit limit, so can
                a message, an answer, a line, an action or a new limit. Nothing was changed or charged. No drop,
                reference or artifact with that id on this account — or the whole surface is absent, which is what an
                account that is not enabled for drops sees. Drops are available to accounts enabled for them; on every
                other account every path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an
                unlisted caller cannot tell an enabled surface from an absent one. On an enabled account the engine
                answers in its own envelope: ``NOT_FOUND`` (an id that does not exist or is not yours),
                ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board that is not yours, before any drop was
                created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact the drop does not hold). The drop is
                not in a state that allows this. ``code`` says which: ``RUN_BUSY`` (it is working on the last message),
                ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this request was on its way, so nothing was
                started), ``REVISION_CONFLICT`` (it changed while your request was in flight — read it again and
                repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step has no priced quote yet),
                ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released), ``QUOTE_MISMATCH`` (the step was priced
                again while the approval was on its way: answer the newer quote), ``KEPT_PRICE_LAPSED`` (too late to
                retry that step safely; if its first try finished, its result appears on the drop),
                ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for the current list),
                ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.approve_drop_spend(id_, body, request_options=request_options))

    def ask_drop(
        self,
        body: V1EngineChatRequest | V1EngineChatRequestDict,
        *,
        x_acd_wait_ms: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DropTurn:
        """Say the next thing to a drop and get its answer with everything it has made. This is the only verb the drop
        needs: research, concepts, a storyboard, a board, a render or a scheduled post are all asked for in words, and
        the engine picks the phase itself. Without a ``run_id`` a new drop is started from the message. Asking costs no
        credits; starting a drop this way needs the Professional plan or higher (402 ``PLAN_REQUIRED``), every message
        is counted per account per day (429 ``DAILY_LIMIT``), and a step that would charge stops for POST
        /v1/engine/runs/{id}/approve and shows up as ``pending_approval``. Send ``Accept: application/json`` for one
        settled turn; the default is a stream (see the tag description). A turn that outlives the wait comes back 202 as
        still working and keeps going; send ``X-ACD-Wait-Ms`` to be answered inside your own client's timeout, then
        follow the drop with GET /v1/engine/runs/{id}. To start from a reference, read it first with POST
        /v1/engine/analyze, then send the first message with ``brief.reference: {"kind": "upload", "url": }``; add
        ``brief.reference_class`` to choose the class yourself. The drop takes the reading as its first step, at no
        charge; sending ``brief.reference_facts`` (the ``facts`` it answered) skips that step. Both
        ``brief.reference_class`` and ``brief.reference_facts`` are dropped while reference reading is off for the
        account.

        Args:
            body: The request body.
            x_acd_wait_ms: With ``Accept: application/json``, how long to hold the request for the turn to settle, in
                milliseconds counted from when the request arrives. Clamped to 5000-110000; without it the route holds a
                turn for 110 seconds. When the wait ends first the answer is 202 and the turn keeps going; nothing is
                cancelled. Ignored on a stream.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The turn settled. ``next_step`` says what to do with what came back.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``PLAN_REQUIRED``: starting a drop needs the plan ``required``
                names, or a higher one. ``error`` and ``message`` carry the same sentence. Nothing was created and
                nothing was counted; a message to a drop this account already has is never refused this way.
                ``INSUFFICIENT_SCOPE``: this request could release a charge and the API key does not carry the
                ``generations:create`` scope. An approval always can, and so does setting a drop to go ahead on its own;
                on a drop that already goes ahead on its own within a credit limit, so can a message, an answer, a line,
                an action or a new limit. Nothing was changed or charged. No drop, reference or artifact with that id on
                this account — or the whole surface is absent, which is what an account that is not enabled for drops
                sees. Drops are available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). The drop is not in a state that allows this. ``code`` says which: ``RUN_BUSY``
                (it is working on the last message), ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this
                request was on its way, so nothing was started), ``REVISION_CONFLICT`` (it changed while your request
                was in flight — read it again and repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step
                has no priced quote yet), ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released),
                ``QUOTE_MISMATCH`` (the step was priced again while the approval was on its way: answer the newer
                quote), ``KEPT_PRICE_LAPSED`` (too late to retry that step safely; if its first try finished, its result
                appears on the drop), ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for
                the current list), ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Either ``DAILY_LIMIT``: this account's messages or new drops
                for the day are used up, nothing was recorded, and ``reset_at`` says when they open again. Or the
                request rate limit, with ``Retry-After``. Unexpected failure on our side, in the engine's own envelope:
                ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the
                drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was charged.
                ``ENGINE_UNAVAILABLE``: the engine is not accepting drops right now, and ``run_id`` names the drop the
                message went to. Retry in a few seconds; nothing was charged. ``error`` is ``DropError | Error |
                DropNotFound | V1EngineChatResponse | RawError``."""
        return unwrap(
            self._with_raw_response.ask_drop(body, x_acd_wait_ms=x_acd_wait_ms, request_options=request_options)
        )

    def create_reference(
        self,
        file: FileInput,
        *,
        x_acd_reference_wait_ms: int | None = 55000,
        rights: str | None = None,
        context: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ReferenceReady:
        """The same call as POST /v1/engine/analyze (analyzeReference), under the resource name that GET
        /v1/engine/references/{id} reads back. Both take the same body and give the same answers: an image or a clip the
        caller has the rights to, read into words at no credit cost, with the media never returned; the file itself is
        deleted once it is read, and only the words are kept.

        Args:
            file: The image (JPEG, PNG or WebP, up to 20 MB) or clip (MP4, MOV or WebM, up to 200 MB). One file.
            x_acd_reference_wait_ms: How long to hold the request for the reading of an image or a clip of up to 30
                seconds, in milliseconds. Clamped to 5000-55000; without it the request waits up to 55000. When the wait
                ends first the answer is 202 ``analyzing`` and the reading finishes on its own. A clip longer than 30
                seconds is answered 202 at once, whatever this says.
            rights: The rights declaration as JSON text, ``{"basis": "own_work", "confirmed": true}``, where ``basis``
                is ``own_work``, ``licensed`` or ``permission``. Required for a video.
            context: Optional: the caller's own words about the reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Stored and read: the words, the class and its confidence.

        Raises:
            ApiError: Refused before anything was stored: ``rights_required`` (a video needs ``rights``),
                ``bad_request`` (neither a file nor a JSON ``url``), ``bad_upload`` (the multipart body could not be
                read: send one file in ``file``), ``bad_url`` (not a public https address), or ``fetch_failed`` (the
                address could not be downloaded). Or ``reference_unreadable``: the clip could not be probed as a video
                or runs longer than 3 minutes (refused before it is stored, and not counted), or it was stored but could
                not be read into words (counted, since its reading started). ``X-Sandbox: true`` is refused in the
                engine's envelope with ``SANDBOX_UNSUPPORTED``. Missing, malformed, revoked, or budget-exhausted API key
                Refused before any of the body is read. ``vision_unavailable``: reading references is not open on this
                account yet; ``features.reference_intake`` on GET /v1/engine/lanes says so ahead of time. Or
                ``insufficient_scope`` (with ``code: INSUFFICIENT_SCOPE``): an API key needs the ``canvas:write`` scope
                to store a reference on the account; a signed-in session and an OAuth token carry it. Nothing was
                stored, read or counted. No drop, reference or artifact with that id on this account — or the whole
                surface is absent, which is what an account that is not enabled for drops sees. Drops are available to
                accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). ``upload_timeout``: the file did not finish arriving within the upload deadline
                (about 3 minutes from its first byte), so nothing was stored or counted; send it again on a faster
                connection, or send a public https link instead. ``too_large``: an image is at most 20 MB and a clip at
                most 200 MB. ``unsupported_type``: a reference is a JPEG, PNG or WebP image, or an MP4, MOV or WebM
                clip, and its contents must be that type: a file whose first bytes do not match the type it was sent as
                is refused the same way. Nothing was stored or counted. Either ``analysis_cap``: this account's
                reference reads for the day are used up, nothing was stored or read, and ``reset_at`` says when they
                start again. It is answered before any of the body is read. Or ``reference_busy``: this account is
                already sending a reference (one at a time), so nothing was stored or counted; wait for it to finish and
                send this one again. Or the request rate limit, with ``Retry-After``. Unexpected failure on our side, in
                the engine's own envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is
                ``TURN_FAILED``, with the drop's ``run_id``; read that drop before sending the message again. Retry
                once; nothing was charged. ``reference_busy``: every place for taking or reading a reference is in use
                right now, so nothing was stored or counted; wait for ``Retry-After`` and send it again. Or
                ``reference_storage_unavailable``: references cannot be stored right now, so nothing was kept; try again
                a little later. Or ``reference_unreadable``: reading is unavailable right now. ``error`` is
                ``V1EngineReferencesResponse | Error | ReferenceErrorModel | DropNotFound |
                V1EngineReferencesResponseCreateReference | DropError | RawError``."""
        return unwrap(
            self._with_raw_response.create_reference(
                file,
                x_acd_reference_wait_ms=x_acd_reference_wait_ms,
                rights=rights,
                context=context,
                request_options=request_options,
            ),
        )

    def delete_drop(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> DropDeleted:
        """Delete one drop and its transcript. Artifacts already delivered elsewhere — a board, a finished render — are
        not touched. Credits already charged are not affected either; there is nothing to give back, because a step only
        charges once it has succeeded. A drop with a paid episode or recreation still running is refused with 409
        ``EPISODE_IN_PROGRESS`` or ``RECREATION_IN_PROGRESS``: stop it first, then delete it once that has ended.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop was deleted.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). The drop is not in a state that allows this. ``code`` says which: ``RUN_BUSY``
                (it is working on the last message), ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this
                request was on its way, so nothing was started), ``REVISION_CONFLICT`` (it changed while your request
                was in flight — read it again and repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step
                has no priced quote yet), ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released),
                ``QUOTE_MISMATCH`` (the step was priced again while the approval was on its way: answer the newer
                quote), ``KEPT_PRICE_LAPSED`` (too late to retry that step safely; if its first try finished, its result
                appears on the drop), ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for
                the current list), ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.delete_drop(id_, request_options=request_options))

    def get_drop(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> DropDetail:
        """Read one drop in full: its phase and status, everything it has made keyed by kind, the decision it is waiting
        on if any, its board link, and its own narration of the work. Costs no credits. Call this to poll while a drop
        is running — the decision it is waiting on is the ``waiting_approval`` task in ``tasks`` together with its quote
        in ``run.entities.quotes``. Each finished video, image or ad may carry ``review`` (a score, a verdict, reasons
        and notes) and, on this read only, the ``actions`` it offers; a retry the review proposed is a
        ``waiting_approval`` task whose ``retry_of`` names the step it makes again. The brief at
        ``run.entities.brief.current`` carries what a reference showed (``reference_class``, ``reference_facts``) and
        the Director's notes the drop planned with (``director_notes``).

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop, its transcript and its steps.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.get_drop(id_, request_options=request_options))

    def get_reference(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> ReferenceRead:
        """Read what was seen in one stored reference, in words only: its kind, whether the reading is still going
        (``analyzing``), done (``ready``) or did not finish (``failed``, with ``error_message``), the reference class
        with its confidence, and the facts. The media itself is never returned (the file itself is deleted once it is
        read, and only the words are kept), and only the account that stored it can read it. Costs no credits. After a
        202 from POST /v1/engine/analyze, poll it every 5 seconds: the reading finishes in the background, a clip longer
        than 30 seconds included, and the status reaches ``ready`` or ``failed`` by itself.

        Args:
            id_: The ``reference_id`` from POST /v1/engine/analyze.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The words read from the reference so far.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.get_reference(id_, request_options=request_options))

    def interject_drop(
        self,
        id_: UUID,
        body: V1EngineRunsInterjectRequest | V1EngineRunsInterjectRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DropRunEnvelope:
        """Add a line to a drop that is already working, to steer the step in flight instead of waiting for it to
        finish. It is recorded on the transcript for the next turn to read rather than written to the drop, so it never
        fights the work in progress. A drop that has finished takes no more lines.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The line was recorded.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``INSUFFICIENT_SCOPE``: this request could release a charge and the
                API key does not carry the ``generations:create`` scope. An approval always can, and so does setting a
                drop to go ahead on its own; on a drop that already goes ahead on its own within a credit limit, so can
                a message, an answer, a line, an action or a new limit. Nothing was changed or charged. No drop,
                reference or artifact with that id on this account — or the whole surface is absent, which is what an
                account that is not enabled for drops sees. Drops are available to accounts enabled for them; on every
                other account every path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an
                unlisted caller cannot tell an enabled surface from an absent one. On an enabled account the engine
                answers in its own envelope: ``NOT_FOUND`` (an id that does not exist or is not yours),
                ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board that is not yours, before any drop was
                created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact the drop does not hold). The drop is
                not in a state that allows this. ``code`` says which: ``RUN_BUSY`` (it is working on the last message),
                ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this request was on its way, so nothing was
                started), ``REVISION_CONFLICT`` (it changed while your request was in flight — read it again and
                repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step has no priced quote yet),
                ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released), ``QUOTE_MISMATCH`` (the step was priced
                again while the approval was on its way: answer the newer quote), ``KEPT_PRICE_LAPSED`` (too late to
                retry that step safely; if its first try finished, its result appears on the drop),
                ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for the current list),
                ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.interject_drop(id_, body, request_options=request_options))

    def list_drops(
        self,
        *,
        limit: int | None = None,
        before: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DropList:
        """List the account's drops, newest first: id, title, goal, phase, status, credits charged so far and the board
        each one builds on. Costs no credits. Start here to pick up a drop from an earlier session.

        Args:
            limit: How many to return, 1-100. Defaults to the server's page size.
            before: Return drops updated before this timestamp, for paging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The account's drops, newest first.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.list_drops(limit=limit, before=before, request_options=request_options))

    def list_lanes(self, *, request_options: RequestOptionsOrDict | None = None) -> DropLanes:
        """List every recipe a drop can follow, as this account may use it today: its name, whether it is open, why not
        when it is closed, and the running times it serves. The same answer says whether this account may start drops at
        all, and which optional parts are on for it: ``features.reference_intake`` (POST /v1/engine/analyze answers) and
        ``features.judge`` (finished pieces are reviewed). Costs no credits and grants nothing: every write checks
        again.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The recipes, this account's access, and the parts that are on for it.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.list_lanes(request_options=request_options))

    def propose_drop(
        self,
        body: V1EngineRunsProposeRequest | V1EngineRunsProposeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DropProposal:
        """Read one pasted product page and propose the fields a drop would start from. No drop is created and no
        credits move: the answer is a proposal to edit and then start from, so a wrong link leaves nothing behind.
        ``confidence`` carries a number for every field that was judged, including the ones that did not clear their
        threshold — a field with a number and no value means the page was read and no option won. A browser can ask for
        the same answer as ``text/event-stream`` (named events ``live``, ``proposal``, ``refused``); without that Accept
        the answer is this JSON.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Fields read from the page, for a person to confirm.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). ``UNREADABLE_PAGE``: the page could not be read well enough to propose
                anything. Either ``RATE_LIMITED``: this account's page reads are used up for now. Or the request rate
                limit, with ``Retry-After``. Unexpected failure on our side, in the engine's own envelope:
                ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the
                drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was charged.
                ``UNAVAILABLE``: reading pages is unavailable right now. Retry in a minute. ``error`` is ``DropError |
                Error | DropNotFound | V1EngineRunsProposeResponse | RawError``."""
        return unwrap(self._with_raw_response.propose_drop(body, request_options=request_options))

    def set_reference_class(
        self,
        id_: UUID,
        body: V1EngineRunsReferenceClassRequest | V1EngineRunsReferenceClassRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DropRunEnvelope:
        """Change the reference class of a drop made from a reference, when the reading got it wrong. It is written on
        the drop's brief and steers what is planned next; the facts stay as they were read and nothing already made
        changes. Costs no credits. While reading references is not open on this account it answers 403
        ``vision_unavailable`` before the body is read, and nothing changes.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop after the change.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``vision_unavailable``: reading references is not open on this
                account, so its class cannot be changed; nothing was read or written. No drop, reference or artifact
                with that id on this account — or the whole surface is absent, which is what an account that is not
                enabled for drops sees. Drops are available to accounts enabled for them; on every other account every
                path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot
                tell an enabled surface from an absent one. On an enabled account the engine answers in its own
                envelope: ``NOT_FOUND`` (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST
                /v1/engine/runs named a board that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND``
                (an action named an artifact the drop does not hold). The drop is not in a state that allows this.
                ``code`` says which: ``RUN_BUSY`` (it is working on the last message), ``RUN_FINISHED``, ``RUN_STOPPED``
                (it was stopped while this request was on its way, so nothing was started), ``REVISION_CONFLICT`` (it
                changed while your request was in flight — read it again and repeat), ``TASK_NOT_AWAITING_APPROVAL``,
                ``QUOTE_UNKNOWN`` (that step has no priced quote yet), ``QUOTE_EXPIRED`` (the price lapsed, so nothing
                was released), ``QUOTE_MISMATCH`` (the step was priced again while the approval was on its way: answer
                the newer quote), ``KEPT_PRICE_LAPSED`` (too late to retry that step safely; if its first try finished,
                its result appears on the drop), ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it
                again for the current list), ``NO_BRIEF`` (there is no settled brief to change yet), or
                ``EPISODE_IN_PROGRESS`` / ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is
                still running: stop the drop first, then delete it once that has ended). Rate limited. Read Retry-After
                (header) or error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying
                sooner extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | ReferenceErrorModel | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.set_reference_class(id_, body, request_options=request_options))

    def share_drop(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> DropShare:
        """Turn one drop into a page anyone holding the link can read. The token is the only authorisation on that page,
        which is why it is not the drop's id. Idempotent on purpose: asking twice returns the same link rather than
        retiring the one already sent. The page itself is never indexed and never cached. The page carries what the drop
        made, each piece's score and the Director's notes; of a reference, only where the material came from, never the
        reference's class or its facts.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The link for this drop.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.share_drop(id_, request_options=request_options))

    def start_drop(
        self,
        body: V1EngineRunsRequest | V1EngineRunsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DropRunEnvelope:
        """Open a drop: one piece of work that can carry a brief from research through concepts, a plan, generation and
        assembly. Give it the goal in a sentence. Starting one only opens it and costs no credits: nothing is planned
        until the brief is sent to POST /v1/engine/chat with this drop's ``run_id``, which begins the planning. Opening
        a drop needs the Professional plan or higher (402 ``PLAN_REQUIRED``) and is counted per account per day (429
        ``DAILY_LIMIT``). The drop may ask clarifying questions before it plans, and every step that would charge
        credits waits for POST /v1/engine/runs/{id}/approve. This endpoint takes no brief and is unchanged by the
        reference flow: to start from a reference, send the first message to POST /v1/engine/chat with
        ``brief.reference`` instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop was created. Nothing has run and nothing was charged.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``PLAN_REQUIRED``: starting a drop needs the plan ``required``
                names, or a higher one. ``error`` and ``message`` carry the same sentence. Nothing was created and
                nothing was counted; a message to a drop this account already has is never refused this way.
                ``INSUFFICIENT_SCOPE``: this request could release a charge and the API key does not carry the
                ``generations:create`` scope. An approval always can, and so does setting a drop to go ahead on its own;
                on a drop that already goes ahead on its own within a credit limit, so can a message, an answer, a line,
                an action or a new limit. Nothing was changed or charged. No drop, reference or artifact with that id on
                this account — or the whole surface is absent, which is what an account that is not enabled for drops
                sees. Drops are available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Either ``DAILY_LIMIT``: this account's new drops for the day are used up,
                nothing was recorded, and ``reset_at`` says when they open again. Or the request rate limit, with
                ``Retry-After``. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On
                POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read
                that drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError |
                Error | DropNotFound | V1EngineRunsResponse | RawError``."""
        return unwrap(self._with_raw_response.start_drop(body, request_options=request_options))

    def stop_drop(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> DropRunEnvelope:
        """Stop a drop and cancel everything it has not started. A step already in flight is left to finish rather than
        killed: it records what it made, and it is the only thing that can still charge, once and only if it succeeds.
        Nothing else on the drop starts after this. Stop never answers 409; when the drop is too busy to stop it answers
        503 ``STOP_BUSY`` with nothing cancelled, and pressing Stop again a second later works.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop was stopped.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``STOP_BUSY``: the drop was busy
                saving work, so it has not stopped and nothing was cancelled. Send the Stop again after ``Retry-After``
                (one second). ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.stop_drop(id_, request_options=request_options))

    def unshare_drop(self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None) -> DropDeleted:
        """Revoke the public link. This deletes the address rather than a permission, so a link someone kept resolves to
        exactly the same answer as a token that was never minted.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The link was revoked.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.unshare_drop(id_, request_options=request_options))

    def update_drop(
        self,
        id_: UUID,
        body: V1EngineRunsRequestUpdateDrop | V1EngineRunsRequestUpdateDropDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> DropRunEnvelope:
        """Change a drop's title or its credit ceiling. ``revision`` is required and must be the one the drop currently
        carries, so two writers cannot silently overwrite each other. Raising ``budget_credits`` also puts back the
        steps the old ceiling was holding: they are priced and judged again against the new number on the next claim,
        which grants nothing by itself.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop after the change.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``INSUFFICIENT_SCOPE``: this request could release a charge and the
                API key does not carry the ``generations:create`` scope. An approval always can, and so does setting a
                drop to go ahead on its own; on a drop that already goes ahead on its own within a credit limit, so can
                a message, an answer, a line, an action or a new limit. Nothing was changed or charged. No drop,
                reference or artifact with that id on this account — or the whole surface is absent, which is what an
                account that is not enabled for drops sees. Drops are available to accounts enabled for them; on every
                other account every path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an
                unlisted caller cannot tell an enabled surface from an absent one. On an enabled account the engine
                answers in its own envelope: ``NOT_FOUND`` (an id that does not exist or is not yours),
                ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board that is not yours, before any drop was
                created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact the drop does not hold). The drop is
                not in a state that allows this. ``code`` says which: ``RUN_BUSY`` (it is working on the last message),
                ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this request was on its way, so nothing was
                started), ``REVISION_CONFLICT`` (it changed while your request was in flight — read it again and
                repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step has no priced quote yet),
                ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released), ``QUOTE_MISMATCH`` (the step was priced
                again while the approval was on its way: answer the newer quote), ``KEPT_PRICE_LAPSED`` (too late to
                retry that step safely; if its first try finished, its result appears on the drop),
                ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for the current list),
                ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(self._with_raw_response.update_drop(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> DropsWithRawResponse:
        return self._with_raw_response


class AsyncDrops:
    def __init__(self, client: AsyncRawClient, server: Server, auth: AsyncAuthSchemes) -> None:
        self._with_raw_response = AsyncDropsWithRawResponse(client, server, auth)

    async def act_on_drop_artifact(
        self,
        id_: UUID,
        action_id: str,
        body: V1EngineRunsActionsRequest | V1EngineRunsActionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DropActionTaken:
        """Run one of the actions an artifact offers in its ``actions`` list on GET /v1/engine/runs/{id}: for example a
        ``try-model-…`` action, which makes a finished piece again on another model. Name the artifact; the action is
        worked out again from the drop as it is now, so one the drop no longer offers is refused with 409
        ``ACTION_UNAVAILABLE``. Nothing here charges by itself: a step that costs credits is priced first and waits for
        POST /v1/engine/runs/{id}/approve like every other step.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            action_id: The ``id`` of one entry in the artifact's ``actions`` list.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The action was taken: the drop, the step it added, and the action as it was offered.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``INSUFFICIENT_SCOPE``: this request could release a charge and the
                API key does not carry the ``generations:create`` scope. An approval always can, and so does setting a
                drop to go ahead on its own; on a drop that already goes ahead on its own within a credit limit, so can
                a message, an answer, a line, an action or a new limit. Nothing was changed or charged. No drop,
                reference or artifact with that id on this account — or the whole surface is absent, which is what an
                account that is not enabled for drops sees. Drops are available to accounts enabled for them; on every
                other account every path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an
                unlisted caller cannot tell an enabled surface from an absent one. On an enabled account the engine
                answers in its own envelope: ``NOT_FOUND`` (an id that does not exist or is not yours),
                ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board that is not yours, before any drop was
                created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact the drop does not hold). The drop is
                not in a state that allows this. ``code`` says which: ``RUN_BUSY`` (it is working on the last message),
                ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this request was on its way, so nothing was
                started), ``REVISION_CONFLICT`` (it changed while your request was in flight — read it again and
                repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step has no priced quote yet),
                ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released), ``QUOTE_MISMATCH`` (the step was priced
                again while the approval was on its way: answer the newer quote), ``KEPT_PRICE_LAPSED`` (too late to
                retry that step safely; if its first try finished, its result appears on the drop),
                ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for the current list),
                ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(
            await self._with_raw_response.act_on_drop_artifact(id_, action_id, body, request_options=request_options)
        )

    async def analyze_reference(
        self,
        file: AsyncFileInput,
        *,
        x_acd_reference_wait_ms: int | None = 55000,
        rights: str | None = None,
        context: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReferenceReady:
        """Read an image or a clip the caller has the rights to into words: a summary, the shots, the cast, the look,
        any lines, and a reference class with a confidence. Send the file as multipart ``file``, or JSON with a public
        https ``url``; a video needs ``rights``. Costs no credits; each account has a daily number of reference reads,
        and a 429 ``analysis_cap`` says when they start again. The media is never returned and never linked: it is held
        privately for this account while it is read, the file itself is deleted once it is read, and only the words are
        kept; GET /v1/engine/references/{id} reads them back. A file whose reading failed is held for the one free
        re-read a drop's own step may make, then deleted. An image, or a clip of up to 30 seconds, is read while the
        request waits (up to 55 seconds, or the ``X-ACD-Reference-Wait-Ms`` the caller sent) and answered 200 with the
        words; a reading that outlasts the wait is answered 202 ``analyzing`` and finishes on its own. A clip longer
        than 30 seconds is stored, answered 202 ``analyzing`` at once, and read in the background: GET
        /v1/engine/references/{id} reaches ``ready``, or ``failed`` with ``error_message``, by itself. A drop started
        from it in the meantime waits for that reading as its first step, and reads the clip itself if the background
        reading was lost; either way the day's read is the one this call took. The day's read is taken only when its
        reading starts, after the file is checked and stored: every refusal before that point (a gate, a 400, 413 or
        415, a clip refused at its probe, a 503) uses none of the day's reads. To make something from it, send the first
        message to POST /v1/engine/chat with ``brief.reference`` set to ``{"kind": "upload", "url": }``. POST
        /v1/engine/references is the same call. Four gates answer before any of the body is read, in this order: 403
        ``vision_unavailable`` (reading references is not open on this account), 429 ``analysis_cap`` (no reads left
        today; looked at, not taken), 503 ``reference_busy`` with ``Retry-After`` (every intake place is taken), and 403
        ``insufficient_scope`` (an API key without ``canvas:write``, because a reference is stored on the account). Then
        the first bytes of a file or a link's body are checked against the type it was sent as, and a mismatch is 415
        ``unsupported_type``.

        Args:
            file: The image (JPEG, PNG or WebP, up to 20 MB) or clip (MP4, MOV or WebM, up to 200 MB). One file.
            x_acd_reference_wait_ms: How long to hold the request for the reading of an image or a clip of up to 30
                seconds, in milliseconds. Clamped to 5000-55000; without it the request waits up to 55000. When the wait
                ends first the answer is 202 ``analyzing`` and the reading finishes on its own. A clip longer than 30
                seconds is answered 202 at once, whatever this says.
            rights: The rights declaration as JSON text, ``{"basis": "own_work", "confirmed": true}``, where ``basis``
                is ``own_work``, ``licensed`` or ``permission``. Required for a video.
            context: Optional: the caller's own words about the reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Stored and read: the words, the class and its confidence.

        Raises:
            ApiError: Refused before anything was stored: ``rights_required`` (a video needs ``rights``),
                ``bad_request`` (neither a file nor a JSON ``url``), ``bad_upload`` (the multipart body could not be
                read: send one file in ``file``), ``bad_url`` (not a public https address), or ``fetch_failed`` (the
                address could not be downloaded). Or ``reference_unreadable``: the clip could not be probed as a video
                or runs longer than 3 minutes (refused before it is stored, and not counted), or it was stored but could
                not be read into words (counted, since its reading started). ``X-Sandbox: true`` is refused in the
                engine's envelope with ``SANDBOX_UNSUPPORTED``. Missing, malformed, revoked, or budget-exhausted API key
                Refused before any of the body is read. ``vision_unavailable``: reading references is not open on this
                account yet; ``features.reference_intake`` on GET /v1/engine/lanes says so ahead of time. Or
                ``insufficient_scope`` (with ``code: INSUFFICIENT_SCOPE``): an API key needs the ``canvas:write`` scope
                to store a reference on the account; a signed-in session and an OAuth token carry it. Nothing was
                stored, read or counted. No drop, reference or artifact with that id on this account — or the whole
                surface is absent, which is what an account that is not enabled for drops sees. Drops are available to
                accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). ``upload_timeout``: the file did not finish arriving within the upload deadline
                (about 3 minutes from its first byte), so nothing was stored or counted; send it again on a faster
                connection, or send a public https link instead. ``too_large``: an image is at most 20 MB and a clip at
                most 200 MB. ``unsupported_type``: a reference is a JPEG, PNG or WebP image, or an MP4, MOV or WebM
                clip, and its contents must be that type: a file whose first bytes do not match the type it was sent as
                is refused the same way. Nothing was stored or counted. Either ``analysis_cap``: this account's
                reference reads for the day are used up, nothing was stored or read, and ``reset_at`` says when they
                start again. It is answered before any of the body is read. Or ``reference_busy``: this account is
                already sending a reference (one at a time), so nothing was stored or counted; wait for it to finish and
                send this one again. Or the request rate limit, with ``Retry-After``. Unexpected failure on our side, in
                the engine's own envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is
                ``TURN_FAILED``, with the drop's ``run_id``; read that drop before sending the message again. Retry
                once; nothing was charged. ``reference_busy``: every place for taking or reading a reference is in use
                right now, so nothing was stored or counted; wait for ``Retry-After`` and send it again. Or
                ``reference_storage_unavailable``: references cannot be stored right now, so nothing was kept; try again
                a little later. Or ``reference_unreadable``: reading is unavailable right now. ``error`` is
                ``V1EngineAnalyzeResponse | Error | ReferenceErrorModel | DropNotFound |
                V1EngineAnalyzeResponseAnalyzeReference | DropError | RawError``."""
        return unwrap(
            await self._with_raw_response.analyze_reference(
                file,
                x_acd_reference_wait_ms=x_acd_reference_wait_ms,
                rights=rights,
                context=context,
                request_options=request_options,
            ),
        )

    async def answer_drop(
        self,
        id_: UUID,
        body: V1EngineRunsAnswerRequest | V1EngineRunsAnswerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DropRunEnvelope:
        """Answer the short questions a drop asked before it can plan, keyed by the question ids it gave. The answers
        are folded into the brief and the turn continues in the background, so this returns as soon as the drop has
        taken them rather than holding the request open; read the drop again, or attach to its stream, for what happens
        next.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The answers were taken and the drop is working again.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``INSUFFICIENT_SCOPE``: this request could release a charge and the
                API key does not carry the ``generations:create`` scope. An approval always can, and so does setting a
                drop to go ahead on its own; on a drop that already goes ahead on its own within a credit limit, so can
                a message, an answer, a line, an action or a new limit. Nothing was changed or charged. No drop,
                reference or artifact with that id on this account — or the whole surface is absent, which is what an
                account that is not enabled for drops sees. Drops are available to accounts enabled for them; on every
                other account every path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an
                unlisted caller cannot tell an enabled surface from an absent one. On an enabled account the engine
                answers in its own envelope: ``NOT_FOUND`` (an id that does not exist or is not yours),
                ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board that is not yours, before any drop was
                created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact the drop does not hold). The drop is
                not in a state that allows this. ``code`` says which: ``RUN_BUSY`` (it is working on the last message),
                ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this request was on its way, so nothing was
                started), ``REVISION_CONFLICT`` (it changed while your request was in flight — read it again and
                repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step has no priced quote yet),
                ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released), ``QUOTE_MISMATCH`` (the step was priced
                again while the approval was on its way: answer the newer quote), ``KEPT_PRICE_LAPSED`` (too late to
                retry that step safely; if its first try finished, its result appears on the drop),
                ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for the current list),
                ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.answer_drop(id_, body, request_options=request_options))

    async def approve_drop_spend(
        self,
        id_: UUID,
        body: V1EngineRunsApproveRequest | V1EngineRunsApproveRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DropApproved:
        """Answer the decision a drop is waiting on. This is the ONLY endpoint that lets a drop charge credits: pass the
        ``task_id`` and ``quote_id`` exactly as the drop gives them in ``pending_approval``, with decision ``approve``
        to let that one step run or ``decline`` to cancel it. The quote fixes the credit ceiling, credits are charged
        only if the step succeeds, and approving the same quote twice does nothing the second time. A quote that is not
        the one on the step is refused, and so is one whose price has lapsed — in that case nothing is released and the
        engine prices the step again by itself, so read the drop for the new ``quote_id``. Approving needs an API key
        with the ``generations:create`` scope.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The decision was recorded. On approve the step runs in the background; on decline it is cancelled and
            nothing is charged.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``INSUFFICIENT_SCOPE``: this request could release a charge and the
                API key does not carry the ``generations:create`` scope. An approval always can, and so does setting a
                drop to go ahead on its own; on a drop that already goes ahead on its own within a credit limit, so can
                a message, an answer, a line, an action or a new limit. Nothing was changed or charged. No drop,
                reference or artifact with that id on this account — or the whole surface is absent, which is what an
                account that is not enabled for drops sees. Drops are available to accounts enabled for them; on every
                other account every path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an
                unlisted caller cannot tell an enabled surface from an absent one. On an enabled account the engine
                answers in its own envelope: ``NOT_FOUND`` (an id that does not exist or is not yours),
                ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board that is not yours, before any drop was
                created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact the drop does not hold). The drop is
                not in a state that allows this. ``code`` says which: ``RUN_BUSY`` (it is working on the last message),
                ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this request was on its way, so nothing was
                started), ``REVISION_CONFLICT`` (it changed while your request was in flight — read it again and
                repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step has no priced quote yet),
                ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released), ``QUOTE_MISMATCH`` (the step was priced
                again while the approval was on its way: answer the newer quote), ``KEPT_PRICE_LAPSED`` (too late to
                retry that step safely; if its first try finished, its result appears on the drop),
                ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for the current list),
                ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.approve_drop_spend(id_, body, request_options=request_options))

    async def ask_drop(
        self,
        body: V1EngineChatRequest | V1EngineChatRequestDict,
        *,
        x_acd_wait_ms: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DropTurn:
        """Say the next thing to a drop and get its answer with everything it has made. This is the only verb the drop
        needs: research, concepts, a storyboard, a board, a render or a scheduled post are all asked for in words, and
        the engine picks the phase itself. Without a ``run_id`` a new drop is started from the message. Asking costs no
        credits; starting a drop this way needs the Professional plan or higher (402 ``PLAN_REQUIRED``), every message
        is counted per account per day (429 ``DAILY_LIMIT``), and a step that would charge stops for POST
        /v1/engine/runs/{id}/approve and shows up as ``pending_approval``. Send ``Accept: application/json`` for one
        settled turn; the default is a stream (see the tag description). A turn that outlives the wait comes back 202 as
        still working and keeps going; send ``X-ACD-Wait-Ms`` to be answered inside your own client's timeout, then
        follow the drop with GET /v1/engine/runs/{id}. To start from a reference, read it first with POST
        /v1/engine/analyze, then send the first message with ``brief.reference: {"kind": "upload", "url": }``; add
        ``brief.reference_class`` to choose the class yourself. The drop takes the reading as its first step, at no
        charge; sending ``brief.reference_facts`` (the ``facts`` it answered) skips that step. Both
        ``brief.reference_class`` and ``brief.reference_facts`` are dropped while reference reading is off for the
        account.

        Args:
            body: The request body.
            x_acd_wait_ms: With ``Accept: application/json``, how long to hold the request for the turn to settle, in
                milliseconds counted from when the request arrives. Clamped to 5000-110000; without it the route holds a
                turn for 110 seconds. When the wait ends first the answer is 202 and the turn keeps going; nothing is
                cancelled. Ignored on a stream.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The turn settled. ``next_step`` says what to do with what came back.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``PLAN_REQUIRED``: starting a drop needs the plan ``required``
                names, or a higher one. ``error`` and ``message`` carry the same sentence. Nothing was created and
                nothing was counted; a message to a drop this account already has is never refused this way.
                ``INSUFFICIENT_SCOPE``: this request could release a charge and the API key does not carry the
                ``generations:create`` scope. An approval always can, and so does setting a drop to go ahead on its own;
                on a drop that already goes ahead on its own within a credit limit, so can a message, an answer, a line,
                an action or a new limit. Nothing was changed or charged. No drop, reference or artifact with that id on
                this account — or the whole surface is absent, which is what an account that is not enabled for drops
                sees. Drops are available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). The drop is not in a state that allows this. ``code`` says which: ``RUN_BUSY``
                (it is working on the last message), ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this
                request was on its way, so nothing was started), ``REVISION_CONFLICT`` (it changed while your request
                was in flight — read it again and repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step
                has no priced quote yet), ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released),
                ``QUOTE_MISMATCH`` (the step was priced again while the approval was on its way: answer the newer
                quote), ``KEPT_PRICE_LAPSED`` (too late to retry that step safely; if its first try finished, its result
                appears on the drop), ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for
                the current list), ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Either ``DAILY_LIMIT``: this account's messages or new drops
                for the day are used up, nothing was recorded, and ``reset_at`` says when they open again. Or the
                request rate limit, with ``Retry-After``. Unexpected failure on our side, in the engine's own envelope:
                ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the
                drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was charged.
                ``ENGINE_UNAVAILABLE``: the engine is not accepting drops right now, and ``run_id`` names the drop the
                message went to. Retry in a few seconds; nothing was charged. ``error`` is ``DropError | Error |
                DropNotFound | V1EngineChatResponse | RawError``."""
        return unwrap(
            await self._with_raw_response.ask_drop(body, x_acd_wait_ms=x_acd_wait_ms, request_options=request_options)
        )

    async def create_reference(
        self,
        file: AsyncFileInput,
        *,
        x_acd_reference_wait_ms: int | None = 55000,
        rights: str | None = None,
        context: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ReferenceReady:
        """The same call as POST /v1/engine/analyze (analyzeReference), under the resource name that GET
        /v1/engine/references/{id} reads back. Both take the same body and give the same answers: an image or a clip the
        caller has the rights to, read into words at no credit cost, with the media never returned; the file itself is
        deleted once it is read, and only the words are kept.

        Args:
            file: The image (JPEG, PNG or WebP, up to 20 MB) or clip (MP4, MOV or WebM, up to 200 MB). One file.
            x_acd_reference_wait_ms: How long to hold the request for the reading of an image or a clip of up to 30
                seconds, in milliseconds. Clamped to 5000-55000; without it the request waits up to 55000. When the wait
                ends first the answer is 202 ``analyzing`` and the reading finishes on its own. A clip longer than 30
                seconds is answered 202 at once, whatever this says.
            rights: The rights declaration as JSON text, ``{"basis": "own_work", "confirmed": true}``, where ``basis``
                is ``own_work``, ``licensed`` or ``permission``. Required for a video.
            context: Optional: the caller's own words about the reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Stored and read: the words, the class and its confidence.

        Raises:
            ApiError: Refused before anything was stored: ``rights_required`` (a video needs ``rights``),
                ``bad_request`` (neither a file nor a JSON ``url``), ``bad_upload`` (the multipart body could not be
                read: send one file in ``file``), ``bad_url`` (not a public https address), or ``fetch_failed`` (the
                address could not be downloaded). Or ``reference_unreadable``: the clip could not be probed as a video
                or runs longer than 3 minutes (refused before it is stored, and not counted), or it was stored but could
                not be read into words (counted, since its reading started). ``X-Sandbox: true`` is refused in the
                engine's envelope with ``SANDBOX_UNSUPPORTED``. Missing, malformed, revoked, or budget-exhausted API key
                Refused before any of the body is read. ``vision_unavailable``: reading references is not open on this
                account yet; ``features.reference_intake`` on GET /v1/engine/lanes says so ahead of time. Or
                ``insufficient_scope`` (with ``code: INSUFFICIENT_SCOPE``): an API key needs the ``canvas:write`` scope
                to store a reference on the account; a signed-in session and an OAuth token carry it. Nothing was
                stored, read or counted. No drop, reference or artifact with that id on this account — or the whole
                surface is absent, which is what an account that is not enabled for drops sees. Drops are available to
                accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). ``upload_timeout``: the file did not finish arriving within the upload deadline
                (about 3 minutes from its first byte), so nothing was stored or counted; send it again on a faster
                connection, or send a public https link instead. ``too_large``: an image is at most 20 MB and a clip at
                most 200 MB. ``unsupported_type``: a reference is a JPEG, PNG or WebP image, or an MP4, MOV or WebM
                clip, and its contents must be that type: a file whose first bytes do not match the type it was sent as
                is refused the same way. Nothing was stored or counted. Either ``analysis_cap``: this account's
                reference reads for the day are used up, nothing was stored or read, and ``reset_at`` says when they
                start again. It is answered before any of the body is read. Or ``reference_busy``: this account is
                already sending a reference (one at a time), so nothing was stored or counted; wait for it to finish and
                send this one again. Or the request rate limit, with ``Retry-After``. Unexpected failure on our side, in
                the engine's own envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is
                ``TURN_FAILED``, with the drop's ``run_id``; read that drop before sending the message again. Retry
                once; nothing was charged. ``reference_busy``: every place for taking or reading a reference is in use
                right now, so nothing was stored or counted; wait for ``Retry-After`` and send it again. Or
                ``reference_storage_unavailable``: references cannot be stored right now, so nothing was kept; try again
                a little later. Or ``reference_unreadable``: reading is unavailable right now. ``error`` is
                ``V1EngineReferencesResponse | Error | ReferenceErrorModel | DropNotFound |
                V1EngineReferencesResponseCreateReference | DropError | RawError``."""
        return unwrap(
            await self._with_raw_response.create_reference(
                file,
                x_acd_reference_wait_ms=x_acd_reference_wait_ms,
                rights=rights,
                context=context,
                request_options=request_options,
            ),
        )

    async def delete_drop(self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None) -> DropDeleted:
        """Delete one drop and its transcript. Artifacts already delivered elsewhere — a board, a finished render — are
        not touched. Credits already charged are not affected either; there is nothing to give back, because a step only
        charges once it has succeeded. A drop with a paid episode or recreation still running is refused with 409
        ``EPISODE_IN_PROGRESS`` or ``RECREATION_IN_PROGRESS``: stop it first, then delete it once that has ended.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop was deleted.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). The drop is not in a state that allows this. ``code`` says which: ``RUN_BUSY``
                (it is working on the last message), ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this
                request was on its way, so nothing was started), ``REVISION_CONFLICT`` (it changed while your request
                was in flight — read it again and repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step
                has no priced quote yet), ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released),
                ``QUOTE_MISMATCH`` (the step was priced again while the approval was on its way: answer the newer
                quote), ``KEPT_PRICE_LAPSED`` (too late to retry that step safely; if its first try finished, its result
                appears on the drop), ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for
                the current list), ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.delete_drop(id_, request_options=request_options))

    async def get_drop(self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None) -> DropDetail:
        """Read one drop in full: its phase and status, everything it has made keyed by kind, the decision it is waiting
        on if any, its board link, and its own narration of the work. Costs no credits. Call this to poll while a drop
        is running — the decision it is waiting on is the ``waiting_approval`` task in ``tasks`` together with its quote
        in ``run.entities.quotes``. Each finished video, image or ad may carry ``review`` (a score, a verdict, reasons
        and notes) and, on this read only, the ``actions`` it offers; a retry the review proposed is a
        ``waiting_approval`` task whose ``retry_of`` names the step it makes again. The brief at
        ``run.entities.brief.current`` carries what a reference showed (``reference_class``, ``reference_facts``) and
        the Director's notes the drop planned with (``director_notes``).

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop, its transcript and its steps.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.get_drop(id_, request_options=request_options))

    async def get_reference(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ReferenceRead:
        """Read what was seen in one stored reference, in words only: its kind, whether the reading is still going
        (``analyzing``), done (``ready``) or did not finish (``failed``, with ``error_message``), the reference class
        with its confidence, and the facts. The media itself is never returned (the file itself is deleted once it is
        read, and only the words are kept), and only the account that stored it can read it. Costs no credits. After a
        202 from POST /v1/engine/analyze, poll it every 5 seconds: the reading finishes in the background, a clip longer
        than 30 seconds included, and the status reaches ``ready`` or ``failed`` by itself.

        Args:
            id_: The ``reference_id`` from POST /v1/engine/analyze.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The words read from the reference so far.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.get_reference(id_, request_options=request_options))

    async def interject_drop(
        self,
        id_: UUID,
        body: V1EngineRunsInterjectRequest | V1EngineRunsInterjectRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DropRunEnvelope:
        """Add a line to a drop that is already working, to steer the step in flight instead of waiting for it to
        finish. It is recorded on the transcript for the next turn to read rather than written to the drop, so it never
        fights the work in progress. A drop that has finished takes no more lines.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The line was recorded.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``INSUFFICIENT_SCOPE``: this request could release a charge and the
                API key does not carry the ``generations:create`` scope. An approval always can, and so does setting a
                drop to go ahead on its own; on a drop that already goes ahead on its own within a credit limit, so can
                a message, an answer, a line, an action or a new limit. Nothing was changed or charged. No drop,
                reference or artifact with that id on this account — or the whole surface is absent, which is what an
                account that is not enabled for drops sees. Drops are available to accounts enabled for them; on every
                other account every path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an
                unlisted caller cannot tell an enabled surface from an absent one. On an enabled account the engine
                answers in its own envelope: ``NOT_FOUND`` (an id that does not exist or is not yours),
                ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board that is not yours, before any drop was
                created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact the drop does not hold). The drop is
                not in a state that allows this. ``code`` says which: ``RUN_BUSY`` (it is working on the last message),
                ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this request was on its way, so nothing was
                started), ``REVISION_CONFLICT`` (it changed while your request was in flight — read it again and
                repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step has no priced quote yet),
                ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released), ``QUOTE_MISMATCH`` (the step was priced
                again while the approval was on its way: answer the newer quote), ``KEPT_PRICE_LAPSED`` (too late to
                retry that step safely; if its first try finished, its result appears on the drop),
                ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for the current list),
                ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.interject_drop(id_, body, request_options=request_options))

    async def list_drops(
        self,
        *,
        limit: int | None = None,
        before: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DropList:
        """List the account's drops, newest first: id, title, goal, phase, status, credits charged so far and the board
        each one builds on. Costs no credits. Start here to pick up a drop from an earlier session.

        Args:
            limit: How many to return, 1-100. Defaults to the server's page size.
            before: Return drops updated before this timestamp, for paging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The account's drops, newest first.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(
            await self._with_raw_response.list_drops(limit=limit, before=before, request_options=request_options)
        )

    async def list_lanes(self, *, request_options: AsyncRequestOptionsOrDict | None = None) -> DropLanes:
        """List every recipe a drop can follow, as this account may use it today: its name, whether it is open, why not
        when it is closed, and the running times it serves. The same answer says whether this account may start drops at
        all, and which optional parts are on for it: ``features.reference_intake`` (POST /v1/engine/analyze answers) and
        ``features.judge`` (finished pieces are reviewed). Costs no credits and grants nothing: every write checks
        again.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The recipes, this account's access, and the parts that are on for it.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.list_lanes(request_options=request_options))

    async def propose_drop(
        self,
        body: V1EngineRunsProposeRequest | V1EngineRunsProposeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DropProposal:
        """Read one pasted product page and propose the fields a drop would start from. No drop is created and no
        credits move: the answer is a proposal to edit and then start from, so a wrong link leaves nothing behind.
        ``confidence`` carries a number for every field that was judged, including the ones that did not clear their
        threshold — a field with a number and no value means the page was read and no option won. A browser can ask for
        the same answer as ``text/event-stream`` (named events ``live``, ``proposal``, ``refused``); without that Accept
        the answer is this JSON.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            Fields read from the page, for a person to confirm.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). ``UNREADABLE_PAGE``: the page could not be read well enough to propose
                anything. Either ``RATE_LIMITED``: this account's page reads are used up for now. Or the request rate
                limit, with ``Retry-After``. Unexpected failure on our side, in the engine's own envelope:
                ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the
                drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was charged.
                ``UNAVAILABLE``: reading pages is unavailable right now. Retry in a minute. ``error`` is ``DropError |
                Error | DropNotFound | V1EngineRunsProposeResponse | RawError``."""
        return unwrap(await self._with_raw_response.propose_drop(body, request_options=request_options))

    async def set_reference_class(
        self,
        id_: UUID,
        body: V1EngineRunsReferenceClassRequest | V1EngineRunsReferenceClassRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DropRunEnvelope:
        """Change the reference class of a drop made from a reference, when the reading got it wrong. It is written on
        the drop's brief and steers what is planned next; the facts stay as they were read and nothing already made
        changes. Costs no credits. While reading references is not open on this account it answers 403
        ``vision_unavailable`` before the body is read, and nothing changes.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop after the change.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``vision_unavailable``: reading references is not open on this
                account, so its class cannot be changed; nothing was read or written. No drop, reference or artifact
                with that id on this account — or the whole surface is absent, which is what an account that is not
                enabled for drops sees. Drops are available to accounts enabled for them; on every other account every
                path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot
                tell an enabled surface from an absent one. On an enabled account the engine answers in its own
                envelope: ``NOT_FOUND`` (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST
                /v1/engine/runs named a board that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND``
                (an action named an artifact the drop does not hold). The drop is not in a state that allows this.
                ``code`` says which: ``RUN_BUSY`` (it is working on the last message), ``RUN_FINISHED``, ``RUN_STOPPED``
                (it was stopped while this request was on its way, so nothing was started), ``REVISION_CONFLICT`` (it
                changed while your request was in flight — read it again and repeat), ``TASK_NOT_AWAITING_APPROVAL``,
                ``QUOTE_UNKNOWN`` (that step has no priced quote yet), ``QUOTE_EXPIRED`` (the price lapsed, so nothing
                was released), ``QUOTE_MISMATCH`` (the step was priced again while the approval was on its way: answer
                the newer quote), ``KEPT_PRICE_LAPSED`` (too late to retry that step safely; if its first try finished,
                its result appears on the drop), ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it
                again for the current list), ``NO_BRIEF`` (there is no settled brief to change yet), or
                ``EPISODE_IN_PROGRESS`` / ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is
                still running: stop the drop first, then delete it once that has ended). Rate limited. Read Retry-After
                (header) or error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying
                sooner extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | ReferenceErrorModel | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.set_reference_class(id_, body, request_options=request_options))

    async def share_drop(self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None) -> DropShare:
        """Turn one drop into a page anyone holding the link can read. The token is the only authorisation on that page,
        which is why it is not the drop's id. Idempotent on purpose: asking twice returns the same link rather than
        retiring the one already sent. The page itself is never indexed and never cached. The page carries what the drop
        made, each piece's score and the Director's notes; of a reference, only where the material came from, never the
        reference's class or its facts.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The link for this drop.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.share_drop(id_, request_options=request_options))

    async def start_drop(
        self,
        body: V1EngineRunsRequest | V1EngineRunsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DropRunEnvelope:
        """Open a drop: one piece of work that can carry a brief from research through concepts, a plan, generation and
        assembly. Give it the goal in a sentence. Starting one only opens it and costs no credits: nothing is planned
        until the brief is sent to POST /v1/engine/chat with this drop's ``run_id``, which begins the planning. Opening
        a drop needs the Professional plan or higher (402 ``PLAN_REQUIRED``) and is counted per account per day (429
        ``DAILY_LIMIT``). The drop may ask clarifying questions before it plans, and every step that would charge
        credits waits for POST /v1/engine/runs/{id}/approve. This endpoint takes no brief and is unchanged by the
        reference flow: to start from a reference, send the first message to POST /v1/engine/chat with
        ``brief.reference`` instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop was created. Nothing has run and nothing was charged.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``PLAN_REQUIRED``: starting a drop needs the plan ``required``
                names, or a higher one. ``error`` and ``message`` carry the same sentence. Nothing was created and
                nothing was counted; a message to a drop this account already has is never refused this way.
                ``INSUFFICIENT_SCOPE``: this request could release a charge and the API key does not carry the
                ``generations:create`` scope. An approval always can, and so does setting a drop to go ahead on its own;
                on a drop that already goes ahead on its own within a credit limit, so can a message, an answer, a line,
                an action or a new limit. Nothing was changed or charged. No drop, reference or artifact with that id on
                this account — or the whole surface is absent, which is what an account that is not enabled for drops
                sees. Drops are available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Either ``DAILY_LIMIT``: this account's new drops for the day are used up,
                nothing was recorded, and ``reset_at`` says when they open again. Or the request rate limit, with
                ``Retry-After``. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On
                POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read
                that drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError |
                Error | DropNotFound | V1EngineRunsResponse | RawError``."""
        return unwrap(await self._with_raw_response.start_drop(body, request_options=request_options))

    async def stop_drop(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> DropRunEnvelope:
        """Stop a drop and cancel everything it has not started. A step already in flight is left to finish rather than
        killed: it records what it made, and it is the only thing that can still charge, once and only if it succeeds.
        Nothing else on the drop starts after this. Stop never answers 409; when the drop is too busy to stop it answers
        503 ``STOP_BUSY`` with nothing cancelled, and pressing Stop again a second later works.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop was stopped.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``STOP_BUSY``: the drop was busy
                saving work, so it has not stopped and nothing was cancelled. Send the Stop again after ``Retry-After``
                (one second). ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.stop_drop(id_, request_options=request_options))

    async def unshare_drop(self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None) -> DropDeleted:
        """Revoke the public link. This deletes the address rather than a permission, so a link someone kept resolves to
        exactly the same answer as a token that was never minted.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The link was revoked.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key No drop, reference or artifact with that id on this account — or
                the whole surface is absent, which is what an account that is not enabled for drops sees. Drops are
                available to accounts enabled for them; on every other account every path below answers
                ``{"error":{"code":"not_found"}}`` and nothing else, so an unlisted caller cannot tell an enabled
                surface from an absent one. On an enabled account the engine answers in its own envelope: ``NOT_FOUND``
                (an id that does not exist or is not yours), ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board
                that is not yours, before any drop was created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact
                the drop does not hold). Rate limited. Read Retry-After (header) or error.retry_after_seconds (body) —
                they carry the same number — and wait that long. Retrying sooner extends the window rather than
                shortening it. Unexpected failure on our side, in the engine's own envelope: ``INTERNAL_ERROR``. On POST
                /v1/engine/chat a turn that could not finish is ``TURN_FAILED``, with the drop's ``run_id``; read that
                drop before sending the message again. Retry once; nothing was charged. ``error`` is ``DropError | Error
                | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.unshare_drop(id_, request_options=request_options))

    async def update_drop(
        self,
        id_: UUID,
        body: V1EngineRunsRequestUpdateDrop | V1EngineRunsRequestUpdateDropDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> DropRunEnvelope:
        """Change a drop's title or its credit ceiling. ``revision`` is required and must be the one the drop currently
        carries, so two writers cannot silently overwrite each other. Raising ``budget_credits`` also puts back the
        steps the old ceiling was holding: they are priced and judged again against the new number on the next claim,
        which grants nothing by itself.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            The drop after the change.

        Raises:
            ApiError: The request was refused before anything happened. ``code`` says why: ``INVALID_REQUEST`` (the body
                failed validation; ``details`` names the fields), ``BRIEF_UNSUPPORTED`` (the brief cannot be served as
                asked; ``reasons`` says why), ``RUN_LIMIT_REQUIRED`` (a drop that goes ahead without asking needs a
                credit limit from 1 to 10,000 in ``budget_credits``), ``QUOTE_MISMATCH`` (that quote is not the one on
                the step), ``INVALID_URL`` (POST /v1/engine/runs/propose was given a page it may not read), or
                ``SANDBOX_UNSUPPORTED`` (``X-Sandbox: true`` was sent: a drop has no sandbox mode). Missing, malformed,
                revoked, or budget-exhausted API key ``INSUFFICIENT_SCOPE``: this request could release a charge and the
                API key does not carry the ``generations:create`` scope. An approval always can, and so does setting a
                drop to go ahead on its own; on a drop that already goes ahead on its own within a credit limit, so can
                a message, an answer, a line, an action or a new limit. Nothing was changed or charged. No drop,
                reference or artifact with that id on this account — or the whole surface is absent, which is what an
                account that is not enabled for drops sees. Drops are available to accounts enabled for them; on every
                other account every path below answers ``{"error":{"code":"not_found"}}`` and nothing else, so an
                unlisted caller cannot tell an enabled surface from an absent one. On an enabled account the engine
                answers in its own envelope: ``NOT_FOUND`` (an id that does not exist or is not yours),
                ``CANVAS_NOT_FOUND`` (POST /v1/engine/runs named a board that is not yours, before any drop was
                created), or ``ARTIFACT_NOT_FOUND`` (an action named an artifact the drop does not hold). The drop is
                not in a state that allows this. ``code`` says which: ``RUN_BUSY`` (it is working on the last message),
                ``RUN_FINISHED``, ``RUN_STOPPED`` (it was stopped while this request was on its way, so nothing was
                started), ``REVISION_CONFLICT`` (it changed while your request was in flight — read it again and
                repeat), ``TASK_NOT_AWAITING_APPROVAL``, ``QUOTE_UNKNOWN`` (that step has no priced quote yet),
                ``QUOTE_EXPIRED`` (the price lapsed, so nothing was released), ``QUOTE_MISMATCH`` (the step was priced
                again while the approval was on its way: answer the newer quote), ``KEPT_PRICE_LAPSED`` (too late to
                retry that step safely; if its first try finished, its result appears on the drop),
                ``ACTION_UNAVAILABLE`` (the drop no longer offers that action — read it again for the current list),
                ``NO_BRIEF`` (there is no settled brief to change yet), or ``EPISODE_IN_PROGRESS`` /
                ``RECREATION_IN_PROGRESS`` (a delete while a paid episode or recreation is still running: stop the drop
                first, then delete it once that has ended). Rate limited. Read Retry-After (header) or
                error.retry_after_seconds (body) — they carry the same number — and wait that long. Retrying sooner
                extends the window rather than shortening it. Unexpected failure on our side, in the engine's own
                envelope: ``INTERNAL_ERROR``. On POST /v1/engine/chat a turn that could not finish is ``TURN_FAILED``,
                with the drop's ``run_id``; read that drop before sending the message again. Retry once; nothing was
                charged. ``error`` is ``DropError | Error | DropNotFound | RawError``."""
        return unwrap(await self._with_raw_response.update_drop(id_, body, request_options=request_options))

    @property
    def with_raw_response(self) -> AsyncDropsWithRawResponse:
        return self._with_raw_response


class DropsWithRawResponse(SecuredRawResponse[RawClient, Server, AuthSchemes]):
    def act_on_drop_artifact(
        self,
        id_: UUID,
        action_id: str,
        body: V1EngineRunsActionsRequest | V1EngineRunsActionsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DropActionTaken, ActOnDropArtifactErrorBody]:
        """Run one of the actions an artifact offers in its ``actions`` list on GET /v1/engine/runs/{id}: for example a
        ``try-model-…`` action, which makes a finished piece again on another model. Name the artifact; the action is
        worked out again from the drop as it is now, so one the drop no longer offers is refused with 409
        ``ACTION_UNAVAILABLE``. Nothing here charges by itself: a step that costs credits is priced first and waits for
        POST /v1/engine/runs/{id}/approve like every other step.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            action_id: The ``id`` of one entry in the artifact's ``actions`` list.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/actions/{actionId}"),
            path_params=[param[UUID]("id", id_), param[str]("actionId", action_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsActionsRequest | V1EngineRunsActionsRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropActionTaken],
            error_mapper=act_on_drop_artifact_error_mapper,
            request_options=request_options,
        )

    def analyze_reference(
        self,
        file: FileInput,
        *,
        x_acd_reference_wait_ms: int | None = 55000,
        rights: str | None = None,
        context: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReferenceReady, AnalyzeReferenceErrorBody]:
        """Read an image or a clip the caller has the rights to into words: a summary, the shots, the cast, the look,
        any lines, and a reference class with a confidence. Send the file as multipart ``file``, or JSON with a public
        https ``url``; a video needs ``rights``. Costs no credits; each account has a daily number of reference reads,
        and a 429 ``analysis_cap`` says when they start again. The media is never returned and never linked: it is held
        privately for this account while it is read, the file itself is deleted once it is read, and only the words are
        kept; GET /v1/engine/references/{id} reads them back. A file whose reading failed is held for the one free
        re-read a drop's own step may make, then deleted. An image, or a clip of up to 30 seconds, is read while the
        request waits (up to 55 seconds, or the ``X-ACD-Reference-Wait-Ms`` the caller sent) and answered 200 with the
        words; a reading that outlasts the wait is answered 202 ``analyzing`` and finishes on its own. A clip longer
        than 30 seconds is stored, answered 202 ``analyzing`` at once, and read in the background: GET
        /v1/engine/references/{id} reaches ``ready``, or ``failed`` with ``error_message``, by itself. A drop started
        from it in the meantime waits for that reading as its first step, and reads the clip itself if the background
        reading was lost; either way the day's read is the one this call took. The day's read is taken only when its
        reading starts, after the file is checked and stored: every refusal before that point (a gate, a 400, 413 or
        415, a clip refused at its probe, a 503) uses none of the day's reads. To make something from it, send the first
        message to POST /v1/engine/chat with ``brief.reference`` set to ``{"kind": "upload", "url": }``. POST
        /v1/engine/references is the same call. Four gates answer before any of the body is read, in this order: 403
        ``vision_unavailable`` (reading references is not open on this account), 429 ``analysis_cap`` (no reads left
        today; looked at, not taken), 503 ``reference_busy`` with ``Retry-After`` (every intake place is taken), and 403
        ``insufficient_scope`` (an API key without ``canvas:write``, because a reference is stored on the account). Then
        the first bytes of a file or a link's body are checked against the type it was sent as, and a mismatch is 415
        ``unsupported_type``.

        Args:
            file: The image (JPEG, PNG or WebP, up to 20 MB) or clip (MP4, MOV or WebM, up to 200 MB). One file.
            x_acd_reference_wait_ms: How long to hold the request for the reading of an image or a clip of up to 30
                seconds, in milliseconds. Clamped to 5000-55000; without it the request waits up to 55000. When the wait
                ends first the answer is 202 ``analyzing`` and the reading finishes on its own. A clip longer than 30
                seconds is answered 202 at once, whatever this says.
            rights: The rights declaration as JSON text, ``{"basis": "own_work", "confirmed": true}``, where ``basis``
                is ``own_work``, ``licensed`` or ``permission``. Required for a video.
            context: Optional: the caller's own words about the reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/analyze"),
            headers=[
                param[int | None]("X-ACD-Reference-Wait-Ms", x_acd_reference_wait_ms),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=multipart_body(
                file_part("file", file), param[str | None]("rights", rights), param[str | None]("context", context)
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ReferenceReady],
            error_mapper=analyze_reference_error_mapper,
            request_options=request_options,
        )

    def answer_drop(
        self,
        id_: UUID,
        body: V1EngineRunsAnswerRequest | V1EngineRunsAnswerRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DropRunEnvelope, AnswerDropErrorBody]:
        """Answer the short questions a drop asked before it can plan, keyed by the question ids it gave. The answers
        are folded into the brief and the turn continues in the background, so this returns as soon as the drop has
        taken them rather than holding the request open; read the drop again, or attach to its stream, for what happens
        next.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/answer"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsAnswerRequest | V1EngineRunsAnswerRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropRunEnvelope],
            error_mapper=answer_drop_error_mapper,
            request_options=request_options,
        )

    def approve_drop_spend(
        self,
        id_: UUID,
        body: V1EngineRunsApproveRequest | V1EngineRunsApproveRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DropApproved, ApproveDropSpendErrorBody]:
        """Answer the decision a drop is waiting on. This is the ONLY endpoint that lets a drop charge credits: pass the
        ``task_id`` and ``quote_id`` exactly as the drop gives them in ``pending_approval``, with decision ``approve``
        to let that one step run or ``decline`` to cancel it. The quote fixes the credit ceiling, credits are charged
        only if the step succeeds, and approving the same quote twice does nothing the second time. A quote that is not
        the one on the step is refused, and so is one whose price has lapsed — in that case nothing is released and the
        engine prices the step again by itself, so read the drop for the new ``quote_id``. Approving needs an API key
        with the ``generations:create`` scope.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/approve"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsApproveRequest | V1EngineRunsApproveRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropApproved],
            error_mapper=approve_drop_spend_error_mapper,
            request_options=request_options,
        )

    def ask_drop(
        self,
        body: V1EngineChatRequest | V1EngineChatRequestDict,
        *,
        x_acd_wait_ms: int | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DropTurn, AskDropErrorBody]:
        """Say the next thing to a drop and get its answer with everything it has made. This is the only verb the drop
        needs: research, concepts, a storyboard, a board, a render or a scheduled post are all asked for in words, and
        the engine picks the phase itself. Without a ``run_id`` a new drop is started from the message. Asking costs no
        credits; starting a drop this way needs the Professional plan or higher (402 ``PLAN_REQUIRED``), every message
        is counted per account per day (429 ``DAILY_LIMIT``), and a step that would charge stops for POST
        /v1/engine/runs/{id}/approve and shows up as ``pending_approval``. Send ``Accept: application/json`` for one
        settled turn; the default is a stream (see the tag description). A turn that outlives the wait comes back 202 as
        still working and keeps going; send ``X-ACD-Wait-Ms`` to be answered inside your own client's timeout, then
        follow the drop with GET /v1/engine/runs/{id}. To start from a reference, read it first with POST
        /v1/engine/analyze, then send the first message with ``brief.reference: {"kind": "upload", "url": }``; add
        ``brief.reference_class`` to choose the class yourself. The drop takes the reading as its first step, at no
        charge; sending ``brief.reference_facts`` (the ``facts`` it answered) skips that step. Both
        ``brief.reference_class`` and ``brief.reference_facts`` are dropped while reference reading is off for the
        account.

        Args:
            body: The request body.
            x_acd_wait_ms: With ``Accept: application/json``, how long to hold the request for the turn to settle, in
                milliseconds counted from when the request arrives. Clamped to 5000-110000; without it the route holds a
                turn for 110 seconds. When the wait ends first the answer is 202 and the turn keeps going; nothing is
                cancelled. Ignored on a stream.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/chat"),
            headers=[param[int | None]("X-ACD-Wait-Ms", x_acd_wait_ms), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineChatRequest | V1EngineChatRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropTurn],
            error_mapper=ask_drop_error_mapper,
            request_options=request_options,
        )

    def create_reference(
        self,
        file: FileInput,
        *,
        x_acd_reference_wait_ms: int | None = 55000,
        rights: str | None = None,
        context: str | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[ReferenceReady, CreateReferenceErrorBody]:
        """The same call as POST /v1/engine/analyze (analyzeReference), under the resource name that GET
        /v1/engine/references/{id} reads back. Both take the same body and give the same answers: an image or a clip the
        caller has the rights to, read into words at no credit cost, with the media never returned; the file itself is
        deleted once it is read, and only the words are kept.

        Args:
            file: The image (JPEG, PNG or WebP, up to 20 MB) or clip (MP4, MOV or WebM, up to 200 MB). One file.
            x_acd_reference_wait_ms: How long to hold the request for the reading of an image or a clip of up to 30
                seconds, in milliseconds. Clamped to 5000-55000; without it the request waits up to 55000. When the wait
                ends first the answer is 202 ``analyzing`` and the reading finishes on its own. A clip longer than 30
                seconds is answered 202 at once, whatever this says.
            rights: The rights declaration as JSON text, ``{"basis": "own_work", "confirmed": true}``, where ``basis``
                is ``own_work``, ``licensed`` or ``permission``. Required for a video.
            context: Optional: the caller's own words about the reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/references"),
            headers=[
                param[int | None]("X-ACD-Reference-Wait-Ms", x_acd_reference_wait_ms),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=multipart_body(
                file_part("file", file), param[str | None]("rights", rights), param[str | None]("context", context)
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ReferenceReady],
            error_mapper=create_reference_error_mapper,
            request_options=request_options,
        )

    def delete_drop(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DropDeleted, DeleteDropErrorBody]:
        """Delete one drop and its transcript. Artifacts already delivered elsewhere — a board, a finished render — are
        not touched. Credits already charged are not affected either; there is nothing to give back, because a step only
        charges once it has succeeded. A drop with a paid episode or recreation still running is refused with 409
        ``EPISODE_IN_PROGRESS`` or ``RECREATION_IN_PROGRESS``: stop it first, then delete it once that has ended.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/engine/runs/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropDeleted],
            error_mapper=delete_drop_error_mapper,
            request_options=request_options,
        )

    def get_drop(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DropDetail, GetDropErrorBody]:
        """Read one drop in full: its phase and status, everything it has made keyed by kind, the decision it is waiting
        on if any, its board link, and its own narration of the work. Costs no credits. Call this to poll while a drop
        is running — the decision it is waiting on is the ``waiting_approval`` task in ``tasks`` together with its quote
        in ``run.entities.quotes``. Each finished video, image or ad may carry ``review`` (a score, a verdict, reasons
        and notes) and, on this read only, the ``actions`` it offers; a retry the review proposed is a
        ``waiting_approval`` task whose ``retry_of`` names the step it makes again. The brief at
        ``run.entities.brief.current`` carries what a reference showed (``reference_class``, ``reference_facts``) and
        the Director's notes the drop planned with (``director_notes``).

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/engine/runs/{id}"),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropDetail],
            error_mapper=get_drop_error_mapper,
            request_options=request_options,
        )

    def get_reference(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[ReferenceRead, GetReferenceErrorBody]:
        """Read what was seen in one stored reference, in words only: its kind, whether the reading is still going
        (``analyzing``), done (``ready``) or did not finish (``failed``, with ``error_message``), the reference class
        with its confidence, and the facts. The media itself is never returned (the file itself is deleted once it is
        read, and only the words are kept), and only the account that stored it can read it. Costs no credits. After a
        202 from POST /v1/engine/analyze, poll it every 5 seconds: the reading finishes in the background, a clip longer
        than 30 seconds included, and the status reaches ``ready`` or ``failed`` by itself.

        Args:
            id_: The ``reference_id`` from POST /v1/engine/analyze.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/engine/references/{id}"),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[ReferenceRead],
            error_mapper=get_reference_error_mapper,
            request_options=request_options,
        )

    def interject_drop(
        self,
        id_: UUID,
        body: V1EngineRunsInterjectRequest | V1EngineRunsInterjectRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DropRunEnvelope, InterjectDropErrorBody]:
        """Add a line to a drop that is already working, to steer the step in flight instead of waiting for it to
        finish. It is recorded on the transcript for the next turn to read rather than written to the drop, so it never
        fights the work in progress. A drop that has finished takes no more lines.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/interject"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsInterjectRequest | V1EngineRunsInterjectRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropRunEnvelope],
            error_mapper=interject_drop_error_mapper,
            request_options=request_options,
        )

    def list_drops(
        self,
        *,
        limit: int | None = None,
        before: RFC3339DateTime | None = None,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DropList, ListDropsErrorBody]:
        """List the account's drops, newest first: id, title, goal, phase, status, credits charged so far and the board
        each one builds on. Costs no credits. Start here to pick up a drop from an earlier session.

        Args:
            limit: How many to return, 1-100. Defaults to the server's page size.
            before: Return drops updated before this timestamp, for paging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/engine/runs"),
            query_params=[param[int | None]("limit", limit), param[RFC3339DateTime | None]("before", before)],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropList],
            error_mapper=list_drops_error_mapper,
            request_options=request_options,
        )

    def list_lanes(
        self, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DropLanes, ListLanesErrorBody]:
        """List every recipe a drop can follow, as this account may use it today: its name, whether it is open, why not
        when it is closed, and the running times it serves. The same answer says whether this account may start drops at
        all, and which optional parts are on for it: ``features.reference_intake`` (POST /v1/engine/analyze answers) and
        ``features.judge`` (finished pieces are reviewed). Costs no credits and grants nothing: every write checks
        again.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/engine/lanes"),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropLanes],
            error_mapper=list_lanes_error_mapper,
            request_options=request_options,
        )

    def propose_drop(
        self,
        body: V1EngineRunsProposeRequest | V1EngineRunsProposeRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DropProposal, ProposeDropErrorBody]:
        """Read one pasted product page and propose the fields a drop would start from. No drop is created and no
        credits move: the answer is a proposal to edit and then start from, so a wrong link leaves nothing behind.
        ``confidence`` carries a number for every field that was judged, including the ones that did not clear their
        threshold — a field with a number and no value means the page was read and no option won. A browser can ask for
        the same answer as ``text/event-stream`` (named events ``live``, ``proposal``, ``refused``); without that Accept
        the answer is this JSON.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/propose"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsProposeRequest | V1EngineRunsProposeRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropProposal],
            error_mapper=propose_drop_error_mapper,
            request_options=request_options,
        )

    def set_reference_class(
        self,
        id_: UUID,
        body: V1EngineRunsReferenceClassRequest | V1EngineRunsReferenceClassRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DropRunEnvelope, SetReferenceClassErrorBody]:
        """Change the reference class of a drop made from a reference, when the reading got it wrong. It is written on
        the drop's brief and steers what is planned next; the facts stay as they were read and nothing already made
        changes. Costs no credits. While reading references is not open on this account it answers 403
        ``vision_unavailable`` before the body is read, and nothing changes.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/reference-class"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsReferenceClassRequest | V1EngineRunsReferenceClassRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropRunEnvelope],
            error_mapper=set_reference_class_error_mapper,
            request_options=request_options,
        )

    def share_drop(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DropShare, ShareDropErrorBody]:
        """Turn one drop into a page anyone holding the link can read. The token is the only authorisation on that page,
        which is why it is not the drop's id. Idempotent on purpose: asking twice returns the same link rather than
        retiring the one already sent. The page itself is never indexed and never cached. The page carries what the drop
        made, each piece's score and the Director's notes; of a reference, only where the material came from, never the
        reference's class or its facts.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/share"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropShare],
            error_mapper=share_drop_error_mapper,
            request_options=request_options,
        )

    def start_drop(
        self,
        body: V1EngineRunsRequest | V1EngineRunsRequestDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DropRunEnvelope, StartDropErrorBody]:
        """Open a drop: one piece of work that can carry a brief from research through concepts, a plan, generation and
        assembly. Give it the goal in a sentence. Starting one only opens it and costs no credits: nothing is planned
        until the brief is sent to POST /v1/engine/chat with this drop's ``run_id``, which begins the planning. Opening
        a drop needs the Professional plan or higher (402 ``PLAN_REQUIRED``) and is counted per account per day (429
        ``DAILY_LIMIT``). The drop may ask clarifying questions before it plans, and every step that would charge
        credits waits for POST /v1/engine/runs/{id}/approve. This endpoint takes no brief and is unchanged by the
        reference flow: to start from a reference, send the first message to POST /v1/engine/chat with
        ``brief.reference`` instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsRequest | V1EngineRunsRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropRunEnvelope],
            error_mapper=start_drop_error_mapper,
            request_options=request_options,
        )

    def stop_drop(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DropRunEnvelope, StopDropErrorBody]:
        """Stop a drop and cancel everything it has not started. A step already in flight is left to finish rather than
        killed: it records what it made, and it is the only thing that can still charge, once and only if it succeeds.
        Nothing else on the drop starts after this. Stop never answers 409; when the drop is too busy to stop it answers
        503 ``STOP_BUSY`` with nothing cancelled, and pressing Stop again a second later works.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/stop"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropRunEnvelope],
            error_mapper=stop_drop_error_mapper,
            request_options=request_options,
        )

    def unshare_drop(
        self, id_: UUID, *, request_options: RequestOptionsOrDict | None = None
    ) -> ApiResult[DropDeleted, UnshareDropErrorBody]:
        """Revoke the public link. This deletes the address rather than a permission, so a link someone kept resolves to
        exactly the same answer as a token that was never minted.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/engine/runs/{id}/share"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropDeleted],
            error_mapper=unshare_drop_error_mapper,
            request_options=request_options,
        )

    def update_drop(
        self,
        id_: UUID,
        body: V1EngineRunsRequestUpdateDrop | V1EngineRunsRequestUpdateDropDict,
        *,
        request_options: RequestOptionsOrDict | None = None,
    ) -> ApiResult[DropRunEnvelope, UpdateDropErrorBody]:
        """Change a drop's title or its credit ceiling. ``revision`` is required and must be the one the drop currently
        carries, so two writers cannot silently overwrite each other. Raising ``budget_credits`` also puts back the
        steps the old ceiling was holding: they are priced and judged again against the new number on the next claim,
        which grants nothing by itself.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/engine/runs/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsRequestUpdateDrop | V1EngineRunsRequestUpdateDropDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=json_decoder[DropRunEnvelope],
            error_mapper=update_drop_error_mapper,
            request_options=request_options,
        )


class AsyncDropsWithRawResponse(SecuredRawResponse[AsyncRawClient, Server, AsyncAuthSchemes]):
    async def act_on_drop_artifact(
        self,
        id_: UUID,
        action_id: str,
        body: V1EngineRunsActionsRequest | V1EngineRunsActionsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DropActionTaken, ActOnDropArtifactErrorBody]:
        """Run one of the actions an artifact offers in its ``actions`` list on GET /v1/engine/runs/{id}: for example a
        ``try-model-…`` action, which makes a finished piece again on another model. Name the artifact; the action is
        worked out again from the drop as it is now, so one the drop no longer offers is refused with 409
        ``ACTION_UNAVAILABLE``. Nothing here charges by itself: a step that costs credits is priced first and waits for
        POST /v1/engine/runs/{id}/approve like every other step.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            action_id: The ``id`` of one entry in the artifact's ``actions`` list.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/actions/{actionId}"),
            path_params=[param[UUID]("id", id_), param[str]("actionId", action_id)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsActionsRequest | V1EngineRunsActionsRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropActionTaken],
            error_mapper=act_on_drop_artifact_error_mapper,
            request_options=request_options,
        )

    async def analyze_reference(
        self,
        file: AsyncFileInput,
        *,
        x_acd_reference_wait_ms: int | None = 55000,
        rights: str | None = None,
        context: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReferenceReady, AnalyzeReferenceErrorBody]:
        """Read an image or a clip the caller has the rights to into words: a summary, the shots, the cast, the look,
        any lines, and a reference class with a confidence. Send the file as multipart ``file``, or JSON with a public
        https ``url``; a video needs ``rights``. Costs no credits; each account has a daily number of reference reads,
        and a 429 ``analysis_cap`` says when they start again. The media is never returned and never linked: it is held
        privately for this account while it is read, the file itself is deleted once it is read, and only the words are
        kept; GET /v1/engine/references/{id} reads them back. A file whose reading failed is held for the one free
        re-read a drop's own step may make, then deleted. An image, or a clip of up to 30 seconds, is read while the
        request waits (up to 55 seconds, or the ``X-ACD-Reference-Wait-Ms`` the caller sent) and answered 200 with the
        words; a reading that outlasts the wait is answered 202 ``analyzing`` and finishes on its own. A clip longer
        than 30 seconds is stored, answered 202 ``analyzing`` at once, and read in the background: GET
        /v1/engine/references/{id} reaches ``ready``, or ``failed`` with ``error_message``, by itself. A drop started
        from it in the meantime waits for that reading as its first step, and reads the clip itself if the background
        reading was lost; either way the day's read is the one this call took. The day's read is taken only when its
        reading starts, after the file is checked and stored: every refusal before that point (a gate, a 400, 413 or
        415, a clip refused at its probe, a 503) uses none of the day's reads. To make something from it, send the first
        message to POST /v1/engine/chat with ``brief.reference`` set to ``{"kind": "upload", "url": }``. POST
        /v1/engine/references is the same call. Four gates answer before any of the body is read, in this order: 403
        ``vision_unavailable`` (reading references is not open on this account), 429 ``analysis_cap`` (no reads left
        today; looked at, not taken), 503 ``reference_busy`` with ``Retry-After`` (every intake place is taken), and 403
        ``insufficient_scope`` (an API key without ``canvas:write``, because a reference is stored on the account). Then
        the first bytes of a file or a link's body are checked against the type it was sent as, and a mismatch is 415
        ``unsupported_type``.

        Args:
            file: The image (JPEG, PNG or WebP, up to 20 MB) or clip (MP4, MOV or WebM, up to 200 MB). One file.
            x_acd_reference_wait_ms: How long to hold the request for the reading of an image or a clip of up to 30
                seconds, in milliseconds. Clamped to 5000-55000; without it the request waits up to 55000. When the wait
                ends first the answer is 202 ``analyzing`` and the reading finishes on its own. A clip longer than 30
                seconds is answered 202 at once, whatever this says.
            rights: The rights declaration as JSON text, ``{"basis": "own_work", "confirmed": true}``, where ``basis``
                is ``own_work``, ``licensed`` or ``permission``. Required for a video.
            context: Optional: the caller's own words about the reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/analyze"),
            headers=[
                param[int | None]("X-ACD-Reference-Wait-Ms", x_acd_reference_wait_ms),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=multipart_body(
                file_part("file", file), param[str | None]("rights", rights), param[str | None]("context", context)
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ReferenceReady],
            error_mapper=analyze_reference_error_mapper,
            request_options=request_options,
        )

    async def answer_drop(
        self,
        id_: UUID,
        body: V1EngineRunsAnswerRequest | V1EngineRunsAnswerRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DropRunEnvelope, AnswerDropErrorBody]:
        """Answer the short questions a drop asked before it can plan, keyed by the question ids it gave. The answers
        are folded into the brief and the turn continues in the background, so this returns as soon as the drop has
        taken them rather than holding the request open; read the drop again, or attach to its stream, for what happens
        next.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/answer"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsAnswerRequest | V1EngineRunsAnswerRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropRunEnvelope],
            error_mapper=answer_drop_error_mapper,
            request_options=request_options,
        )

    async def approve_drop_spend(
        self,
        id_: UUID,
        body: V1EngineRunsApproveRequest | V1EngineRunsApproveRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DropApproved, ApproveDropSpendErrorBody]:
        """Answer the decision a drop is waiting on. This is the ONLY endpoint that lets a drop charge credits: pass the
        ``task_id`` and ``quote_id`` exactly as the drop gives them in ``pending_approval``, with decision ``approve``
        to let that one step run or ``decline`` to cancel it. The quote fixes the credit ceiling, credits are charged
        only if the step succeeds, and approving the same quote twice does nothing the second time. A quote that is not
        the one on the step is refused, and so is one whose price has lapsed — in that case nothing is released and the
        engine prices the step again by itself, so read the drop for the new ``quote_id``. Approving needs an API key
        with the ``generations:create`` scope.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/approve"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsApproveRequest | V1EngineRunsApproveRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropApproved],
            error_mapper=approve_drop_spend_error_mapper,
            request_options=request_options,
        )

    async def ask_drop(
        self,
        body: V1EngineChatRequest | V1EngineChatRequestDict,
        *,
        x_acd_wait_ms: int | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DropTurn, AskDropErrorBody]:
        """Say the next thing to a drop and get its answer with everything it has made. This is the only verb the drop
        needs: research, concepts, a storyboard, a board, a render or a scheduled post are all asked for in words, and
        the engine picks the phase itself. Without a ``run_id`` a new drop is started from the message. Asking costs no
        credits; starting a drop this way needs the Professional plan or higher (402 ``PLAN_REQUIRED``), every message
        is counted per account per day (429 ``DAILY_LIMIT``), and a step that would charge stops for POST
        /v1/engine/runs/{id}/approve and shows up as ``pending_approval``. Send ``Accept: application/json`` for one
        settled turn; the default is a stream (see the tag description). A turn that outlives the wait comes back 202 as
        still working and keeps going; send ``X-ACD-Wait-Ms`` to be answered inside your own client's timeout, then
        follow the drop with GET /v1/engine/runs/{id}. To start from a reference, read it first with POST
        /v1/engine/analyze, then send the first message with ``brief.reference: {"kind": "upload", "url": }``; add
        ``brief.reference_class`` to choose the class yourself. The drop takes the reading as its first step, at no
        charge; sending ``brief.reference_facts`` (the ``facts`` it answered) skips that step. Both
        ``brief.reference_class`` and ``brief.reference_facts`` are dropped while reference reading is off for the
        account.

        Args:
            body: The request body.
            x_acd_wait_ms: With ``Accept: application/json``, how long to hold the request for the turn to settle, in
                milliseconds counted from when the request arrives. Clamped to 5000-110000; without it the route holds a
                turn for 110 seconds. When the wait ends first the answer is 202 and the turn keeps going; nothing is
                cancelled. Ignored on a stream.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/chat"),
            headers=[param[int | None]("X-ACD-Wait-Ms", x_acd_wait_ms), param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineChatRequest | V1EngineChatRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropTurn],
            error_mapper=ask_drop_error_mapper,
            request_options=request_options,
        )

    async def create_reference(
        self,
        file: AsyncFileInput,
        *,
        x_acd_reference_wait_ms: int | None = 55000,
        rights: str | None = None,
        context: str | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[ReferenceReady, CreateReferenceErrorBody]:
        """The same call as POST /v1/engine/analyze (analyzeReference), under the resource name that GET
        /v1/engine/references/{id} reads back. Both take the same body and give the same answers: an image or a clip the
        caller has the rights to, read into words at no credit cost, with the media never returned; the file itself is
        deleted once it is read, and only the words are kept.

        Args:
            file: The image (JPEG, PNG or WebP, up to 20 MB) or clip (MP4, MOV or WebM, up to 200 MB). One file.
            x_acd_reference_wait_ms: How long to hold the request for the reading of an image or a clip of up to 30
                seconds, in milliseconds. Clamped to 5000-55000; without it the request waits up to 55000. When the wait
                ends first the answer is 202 ``analyzing`` and the reading finishes on its own. A clip longer than 30
                seconds is answered 202 at once, whatever this says.
            rights: The rights declaration as JSON text, ``{"basis": "own_work", "confirmed": true}``, where ``basis``
                is ``own_work``, ``licensed`` or ``permission``. Required for a video.
            context: Optional: the caller's own words about the reference.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/references"),
            headers=[
                param[int | None]("X-ACD-Reference-Wait-Ms", x_acd_reference_wait_ms),
                param[UUID]("Idempotency-Key", uuid4()),
            ],
            body=multipart_body(
                file_part("file", file), param[str | None]("rights", rights), param[str | None]("context", context)
            ),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ReferenceReady],
            error_mapper=create_reference_error_mapper,
            request_options=request_options,
        )

    async def delete_drop(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DropDeleted, DeleteDropErrorBody]:
        """Delete one drop and its transcript. Artifacts already delivered elsewhere — a board, a finished render — are
        not touched. Credits already charged are not affected either; there is nothing to give back, because a step only
        charges once it has succeeded. A drop with a paid episode or recreation still running is refused with 409
        ``EPISODE_IN_PROGRESS`` or ``RECREATION_IN_PROGRESS``: stop it first, then delete it once that has ended.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/engine/runs/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropDeleted],
            error_mapper=delete_drop_error_mapper,
            request_options=request_options,
        )

    async def get_drop(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DropDetail, GetDropErrorBody]:
        """Read one drop in full: its phase and status, everything it has made keyed by kind, the decision it is waiting
        on if any, its board link, and its own narration of the work. Costs no credits. Call this to poll while a drop
        is running — the decision it is waiting on is the ``waiting_approval`` task in ``tasks`` together with its quote
        in ``run.entities.quotes``. Each finished video, image or ad may carry ``review`` (a score, a verdict, reasons
        and notes) and, on this read only, the ``actions`` it offers; a retry the review proposed is a
        ``waiting_approval`` task whose ``retry_of`` names the step it makes again. The brief at
        ``run.entities.brief.current`` carries what a reference showed (``reference_class``, ``reference_facts``) and
        the Director's notes the drop planned with (``director_notes``).

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/engine/runs/{id}"),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropDetail],
            error_mapper=get_drop_error_mapper,
            request_options=request_options,
        )

    async def get_reference(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[ReferenceRead, GetReferenceErrorBody]:
        """Read what was seen in one stored reference, in words only: its kind, whether the reading is still going
        (``analyzing``), done (``ready``) or did not finish (``failed``, with ``error_message``), the reference class
        with its confidence, and the facts. The media itself is never returned (the file itself is deleted once it is
        read, and only the words are kept), and only the account that stored it can read it. Costs no credits. After a
        202 from POST /v1/engine/analyze, poll it every 5 seconds: the reading finishes in the background, a clip longer
        than 30 seconds included, and the status reaches ``ready`` or ``failed`` by itself.

        Args:
            id_: The ``reference_id`` from POST /v1/engine/analyze.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/engine/references/{id}"),
            path_params=[param[UUID]("id", id_)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[ReferenceRead],
            error_mapper=get_reference_error_mapper,
            request_options=request_options,
        )

    async def interject_drop(
        self,
        id_: UUID,
        body: V1EngineRunsInterjectRequest | V1EngineRunsInterjectRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DropRunEnvelope, InterjectDropErrorBody]:
        """Add a line to a drop that is already working, to steer the step in flight instead of waiting for it to
        finish. It is recorded on the transcript for the next turn to read rather than written to the drop, so it never
        fights the work in progress. A drop that has finished takes no more lines.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/interject"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsInterjectRequest | V1EngineRunsInterjectRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropRunEnvelope],
            error_mapper=interject_drop_error_mapper,
            request_options=request_options,
        )

    async def list_drops(
        self,
        *,
        limit: int | None = None,
        before: RFC3339DateTime | None = None,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DropList, ListDropsErrorBody]:
        """List the account's drops, newest first: id, title, goal, phase, status, credits charged so far and the board
        each one builds on. Costs no credits. Start here to pick up a drop from an earlier session.

        Args:
            limit: How many to return, 1-100. Defaults to the server's page size.
            before: Return drops updated before this timestamp, for paging.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/engine/runs"),
            query_params=[param[int | None]("limit", limit), param[RFC3339DateTime | None]("before", before)],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropList],
            error_mapper=list_drops_error_mapper,
            request_options=request_options,
        )

    async def list_lanes(
        self, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DropLanes, ListLanesErrorBody]:
        """List every recipe a drop can follow, as this account may use it today: its name, whether it is open, why not
        when it is closed, and the running times it serves. The same answer says whether this account may start drops at
        all, and which optional parts are on for it: ``features.reference_intake`` (POST /v1/engine/analyze answers) and
        ``features.judge`` (finished pieces are reviewed). Costs no credits and grants nothing: every write checks
        again.

        Args:
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="GET",
            url_template=self._server.default("/v1/engine/lanes"),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropLanes],
            error_mapper=list_lanes_error_mapper,
            request_options=request_options,
        )

    async def propose_drop(
        self,
        body: V1EngineRunsProposeRequest | V1EngineRunsProposeRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DropProposal, ProposeDropErrorBody]:
        """Read one pasted product page and propose the fields a drop would start from. No drop is created and no
        credits move: the answer is a proposal to edit and then start from, so a wrong link leaves nothing behind.
        ``confidence`` carries a number for every field that was judged, including the ones that did not clear their
        threshold — a field with a number and no value means the page was read and no option won. A browser can ask for
        the same answer as ``text/event-stream`` (named events ``live``, ``proposal``, ``refused``); without that Accept
        the answer is this JSON.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/propose"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsProposeRequest | V1EngineRunsProposeRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropProposal],
            error_mapper=propose_drop_error_mapper,
            request_options=request_options,
        )

    async def set_reference_class(
        self,
        id_: UUID,
        body: V1EngineRunsReferenceClassRequest | V1EngineRunsReferenceClassRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DropRunEnvelope, SetReferenceClassErrorBody]:
        """Change the reference class of a drop made from a reference, when the reading got it wrong. It is written on
        the drop's brief and steers what is planned next; the facts stay as they were read and nothing already made
        changes. Costs no credits. While reading references is not open on this account it answers 403
        ``vision_unavailable`` before the body is read, and nothing changes.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/reference-class"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsReferenceClassRequest | V1EngineRunsReferenceClassRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropRunEnvelope],
            error_mapper=set_reference_class_error_mapper,
            request_options=request_options,
        )

    async def share_drop(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DropShare, ShareDropErrorBody]:
        """Turn one drop into a page anyone holding the link can read. The token is the only authorisation on that page,
        which is why it is not the drop's id. Idempotent on purpose: asking twice returns the same link rather than
        retiring the one already sent. The page itself is never indexed and never cached. The page carries what the drop
        made, each piece's score and the Director's notes; of a reference, only where the material came from, never the
        reference's class or its facts.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/share"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropShare],
            error_mapper=share_drop_error_mapper,
            request_options=request_options,
        )

    async def start_drop(
        self,
        body: V1EngineRunsRequest | V1EngineRunsRequestDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DropRunEnvelope, StartDropErrorBody]:
        """Open a drop: one piece of work that can carry a brief from research through concepts, a plan, generation and
        assembly. Give it the goal in a sentence. Starting one only opens it and costs no credits: nothing is planned
        until the brief is sent to POST /v1/engine/chat with this drop's ``run_id``, which begins the planning. Opening
        a drop needs the Professional plan or higher (402 ``PLAN_REQUIRED``) and is counted per account per day (429
        ``DAILY_LIMIT``). The drop may ask clarifying questions before it plans, and every step that would charge
        credits waits for POST /v1/engine/runs/{id}/approve. This endpoint takes no brief and is unchanged by the
        reference flow: to start from a reference, send the first message to POST /v1/engine/chat with
        ``brief.reference`` instead.

        Args:
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs"),
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsRequest | V1EngineRunsRequestDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropRunEnvelope],
            error_mapper=start_drop_error_mapper,
            request_options=request_options,
        )

    async def stop_drop(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DropRunEnvelope, StopDropErrorBody]:
        """Stop a drop and cancel everything it has not started. A step already in flight is left to finish rather than
        killed: it records what it made, and it is the only thing that can still charge, once and only if it succeeds.
        Nothing else on the drop starts after this. Stop never answers 409; when the drop is too busy to stop it answers
        503 ``STOP_BUSY`` with nothing cancelled, and pressing Stop again a second later works.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="POST",
            url_template=self._server.default("/v1/engine/runs/{id}/stop"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropRunEnvelope],
            error_mapper=stop_drop_error_mapper,
            request_options=request_options,
        )

    async def unshare_drop(
        self, id_: UUID, *, request_options: AsyncRequestOptionsOrDict | None = None
    ) -> ApiResult[DropDeleted, UnshareDropErrorBody]:
        """Revoke the public link. This deletes the address rather than a permission, so a link someone kept resolves to
        exactly the same answer as a token that was never minted.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="DELETE",
            url_template=self._server.default("/v1/engine/runs/{id}/share"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropDeleted],
            error_mapper=unshare_drop_error_mapper,
            request_options=request_options,
        )

    async def update_drop(
        self,
        id_: UUID,
        body: V1EngineRunsRequestUpdateDrop | V1EngineRunsRequestUpdateDropDict,
        *,
        request_options: AsyncRequestOptionsOrDict | None = None,
    ) -> ApiResult[DropRunEnvelope, UpdateDropErrorBody]:
        """Change a drop's title or its credit ceiling. ``revision`` is required and must be the one the drop currently
        carries, so two writers cannot silently overwrite each other. Raising ``budget_credits`` also puts back the
        steps the old ceiling was holding: they are priced and judged again against the new number on the next claim,
        which grants nothing by itself.

        Args:
            id_: The drop's id, from POST /v1/engine/runs or GET /v1/engine/runs.
            body: The request body.
            request_options: Per-call overrides for this one request, such as a timeout, extra headers, or its retry
                count and statuses.

        Returns:
            An ``ApiResult`` holding the deserialized response or the error body."""
        return await self._client.execute(
            http_method="PATCH",
            url_template=self._server.default("/v1/engine/runs/{id}"),
            path_params=[param[UUID]("id", id_)],
            headers=[param[UUID]("Idempotency-Key", uuid4())],
            body=json_body[V1EngineRunsRequestUpdateDrop | V1EngineRunsRequestUpdateDropDict](body),
            auth_scheme=self._auth.api_key_auth,
            decoder=async_json_decoder[DropRunEnvelope],
            error_mapper=update_drop_error_mapper,
            request_options=request_options,
        )
