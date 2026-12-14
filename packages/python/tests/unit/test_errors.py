from __future__ import annotations

import httpx

from axonpush.exceptions import AuthenticationError, RateLimitError, ValidationError, from_response


def _resp(
    status: int, body: dict[str, object], headers: dict[str, str] | None = None
) -> httpx.Response:
    return httpx.Response(status, json=body, headers=headers or {})


def test_problem_details_validation_names_the_field() -> None:
    err = from_response(
        _resp(
            422,
            {
                "title": "Unprocessable Entity",
                "status": 422,
                "detail": "validation failed",
                "errors": [
                    {"message": "expected length >= 1", "location": "body.name", "value": ""}
                ],
            },
        )
    )
    assert isinstance(err, ValidationError)
    assert err.message == "validation failed: body.name: expected length >= 1"
    assert err.errors == [{"message": "expected length >= 1", "location": "body.name", "value": ""}]
    assert err.status_code == 422


def test_problem_details_detail_becomes_the_message() -> None:
    err = from_response(
        _resp(401, {"title": "Unauthorized", "status": 401, "detail": "authentication required"})
    )
    assert isinstance(err, AuthenticationError)
    assert str(err) == "authentication required"
    assert err.errors == []


def test_title_is_used_without_detail() -> None:
    assert from_response(
        _resp(429, {"title": "Too Many Requests", "status": 429}, {"retry-after": "3"})
    ).message == ("Too Many Requests")
    err = from_response(_resp(429, {"title": "Too Many Requests"}, {"retry-after": "3"}))
    assert isinstance(err, RateLimitError)
    assert err.retry_after == 3


def test_legacy_envelope_still_wins() -> None:
    err = from_response(
        _resp(400, {"code": "bad", "message": "nope", "hint": "fix it", "requestId": "r1"})
    )
    assert (err.code, err.message, err.hint, err.request_id) == ("bad", "nope", "fix it", "r1")


def test_empty_body_falls_back_to_status() -> None:
    assert from_response(httpx.Response(500, content=b"")).message == "HTTP 500"
