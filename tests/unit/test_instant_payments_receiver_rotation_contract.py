"""Guards on the receiver secret rotation operation as Khipu publishes it.

The Instant Payments document adopted in #65 (audit #64) added
``POST /v3/receivers/{id}/rotateSecret`` (``postReceiverRotateSecret``). The
operation issues a new secret for a child receiver of an integrator merchant
and returns it in the response body; with ``grace_period_hours`` set to 0 the
previous secret stops working immediately.

Like the other receiver endpoints, it is reachable only through the private
``khipu_sdk._generated.instant_payments`` and is not part of the supported
``KhipuClient`` facade. Its response carries a live credential and the call is
not safely retryable, so promoting it onto the facade is a separate decision.
These tests pin that the generated code follows the committed document, that
the facade exposes none of it, and that no public result type gained a secret.
All inputs are synthetic; nothing here talks to Khipu.
"""

from __future__ import annotations

import dataclasses
import datetime as dt
import hashlib
import json
from pathlib import Path

import httpx
import pytest

import khipu_sdk
from khipu_sdk import KhipuClient
from khipu_sdk._generated.instant_payments.api.default import post_receiver_rotate_secret
from khipu_sdk._generated.instant_payments.client import AuthenticatedClient
from khipu_sdk._generated.instant_payments.models import (
    ReceiverPostReceiverRotateSecret,
    ReceiverPostReceiverRotateSecret2,
    ReceiverPostReceiverRotateSecretGracePeriodHours,
)
from khipu_sdk._generated.instant_payments.types import UNSET

REPO = Path(__file__).resolve().parents[2]
INSTANT_SPEC = REPO / "openapi" / "khipu-instant-payments.yaml"
AUTOMATIC_SPEC = REPO / "openapi" / "khipu-automatic-payments.yaml"
LOCK = REPO / "OPENAPI_SPECS.lock.json"

#: ``grace_period_hours`` as Khipu publishes it.
PUBLISHED_GRACE_PERIOD_HOURS = {0, 1, 3, 6, 12, 24}

#: Synthetic values only. Not a real receiver id or secret.
SYNTHETIC_RECEIVER_ID = "synthetic-child-receiver"
SYNTHETIC_SECRET = "0000000000000000000000000000000000000000"


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rotation_body(**overrides):
    body = {
        "receiver_id": 100001,
        "secret": SYNTHETIC_SECRET,
        "secret_expires_date": "2026-11-18T15:30:00Z",
    }
    body.update(overrides)
    return body


def _client(handler) -> AuthenticatedClient:
    return AuthenticatedClient(
        base_url="https://payment-api.khipu.com",
        token="synthetic",
        prefix="",
        auth_header_name="x-api-key",
    ).set_httpx_client(
        httpx.Client(
            base_url="https://payment-api.khipu.com",
            transport=httpx.MockTransport(handler),
        )
    )


class TestCommittedSpecification:
    def test_both_committed_specs_match_the_lock(self):
        lock = json.loads(LOCK.read_text(encoding="utf-8"))
        assert lock["instant_payments"]["sha256"] == _sha256(INSTANT_SPEC)
        assert lock["automatic_payments"]["sha256"] == _sha256(AUTOMATIC_SPEC)

    def test_the_committed_document_declares_the_operation(self):
        text = INSTANT_SPEC.read_text(encoding="utf-8")
        assert "\n  /v3/receivers/{id}/rotateSecret:\n    post:\n" in text
        assert text.count("operationId: postReceiverRotateSecret\n") == 1
        assert "\n    receiver-post-receiver-rotate-secret:\n" in text
        assert "\n    receiver-post-receiver-rotate-secret-2:\n" in text


class TestRequestModel:
    def test_grace_period_covers_exactly_the_published_values(self):
        assert {
            member.value for member in ReceiverPostReceiverRotateSecretGracePeriodHours
        } == PUBLISHED_GRACE_PERIOD_HOURS

    @pytest.mark.parametrize("hours", sorted(PUBLISHED_GRACE_PERIOD_HOURS))
    def test_each_published_grace_period_round_trips(self, hours):
        request = ReceiverPostReceiverRotateSecret.from_dict({"grace_period_hours": hours})
        assert request.grace_period_hours.value == hours
        assert request.to_dict() == {"grace_period_hours": hours}

    @pytest.mark.parametrize("hours", [2, 48, -1])
    def test_unpublished_grace_periods_are_rejected(self, hours):
        with pytest.raises(ValueError):
            ReceiverPostReceiverRotateSecret.from_dict({"grace_period_hours": hours})

    def test_grace_period_is_required(self):
        with pytest.raises(KeyError):
            ReceiverPostReceiverRotateSecret.from_dict({})


class TestResponseModel:
    def test_parses_the_published_fields(self):
        parsed = ReceiverPostReceiverRotateSecret2.from_dict(rotation_body())

        assert parsed.receiver_id == 100001
        assert parsed.secret == SYNTHETIC_SECRET
        assert parsed.secret_expires_date == dt.datetime(2026, 11, 18, 15, 30, tzinfo=dt.timezone.utc)

    def test_secret_expires_date_is_null_after_an_immediate_rotation(self):
        parsed = ReceiverPostReceiverRotateSecret2.from_dict(rotation_body(secret_expires_date=None))
        assert parsed.secret_expires_date is None

    def test_secret_expires_date_is_optional(self):
        body = rotation_body()
        del body["secret_expires_date"]
        assert ReceiverPostReceiverRotateSecret2.from_dict(body).secret_expires_date is UNSET

    @pytest.mark.parametrize("missing", ["receiver_id", "secret"])
    def test_each_required_field_is_enforced(self, missing):
        body = rotation_body()
        del body[missing]
        with pytest.raises(KeyError):
            ReceiverPostReceiverRotateSecret2.from_dict(body)


class TestGeneratedOperation:
    def test_sends_the_published_request_and_parses_the_response(self):
        seen: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            seen.append(request)
            return httpx.Response(200, json=rotation_body())

        parsed = post_receiver_rotate_secret.sync(
            SYNTHETIC_RECEIVER_ID,
            client=_client(handler),
            body=ReceiverPostReceiverRotateSecret(
                grace_period_hours=ReceiverPostReceiverRotateSecretGracePeriodHours.VALUE_6
            ),
        )

        (request,) = seen
        assert request.method == "POST"
        assert request.url.path == f"/v3/receivers/{SYNTHETIC_RECEIVER_ID}/rotateSecret"
        assert json.loads(request.content) == {"grace_period_hours": 6}
        assert isinstance(parsed, ReceiverPostReceiverRotateSecret2)
        assert parsed.secret == SYNTHETIC_SECRET

    def test_the_receiver_id_is_escaped_into_one_path_segment(self):
        seen: list[httpx.Request] = []

        def handler(request: httpx.Request) -> httpx.Response:
            seen.append(request)
            return httpx.Response(200, json=rotation_body())

        post_receiver_rotate_secret.sync_detailed(
            "a/b",
            client=_client(handler),
            body=ReceiverPostReceiverRotateSecret(
                grace_period_hours=ReceiverPostReceiverRotateSecretGracePeriodHours.VALUE_0
            ),
        )

        (request,) = seen
        assert request.url.raw_path == b"/v3/receivers/a%2Fb/rotateSecret"


class TestFacadeDoesNotExposeRotation:
    def test_khipu_client_has_no_receiver_or_secret_operation(self):
        assert not [
            name
            for name in dir(KhipuClient)
            if any(word in name.lower() for word in ("receiver", "rotate", "secret"))
        ]

    def test_the_public_namespace_exports_no_rotation_type(self):
        assert not [
            name
            for name in khipu_sdk.__all__
            if any(word in name.lower() for word in ("receiver", "rotate", "secret"))
        ]

    @pytest.mark.parametrize(
        "result_type",
        [
            khipu_sdk.InstantPaymentCreateResult,
            khipu_sdk.InstantPaymentStatus,
            khipu_sdk.AutomaticSubscriptionCreateResult,
            khipu_sdk.AutomaticSubscriptionStatus,
            khipu_sdk.AutomaticChargeCreateResult,
        ],
    )
    def test_no_public_result_type_carries_a_secret(self, result_type):
        names = {field.name for field in dataclasses.fields(result_type)}
        assert not [name for name in names if "secret" in name or "api_key" in name]
