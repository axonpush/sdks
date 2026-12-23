from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_replay_input_body import CreateReplayInputBody
from ...models.error_model import ErrorModel
from ...models.replay_dto import ReplayDTO
from ...types import UNSET, Response


def _get_kwargs(
    trace_id: str,
    span_id: str,
    *,
    body: CreateReplayInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/traces/{trace_id}/spans/{span_id}/replays".format(
            trace_id=quote(str(trace_id), safe=""),
            span_id=quote(str(span_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | ReplayDTO:
    if response.is_success:
        response_200 = ReplayDTO.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | ReplayDTO]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    trace_id: str,
    span_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateReplayInputBody,
) -> Response[ErrorModel | ReplayDTO]:
    """Re-run a model step with edited input on a configured provider and compare the outcome with the
    original

     Omitted fields keep the step's recorded values. This calls the organisation's model provider and is
    billed by it.

    Args:
        trace_id (str):
        span_id (str):
        body (CreateReplayInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ReplayDTO]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        span_id=span_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    trace_id: str,
    span_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateReplayInputBody,
) -> ErrorModel | ReplayDTO | None:
    """Re-run a model step with edited input on a configured provider and compare the outcome with the
    original

     Omitted fields keep the step's recorded values. This calls the organisation's model provider and is
    billed by it.

    Args:
        trace_id (str):
        span_id (str):
        body (CreateReplayInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ReplayDTO
    """

    return sync_detailed(
        trace_id=trace_id,
        span_id=span_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    trace_id: str,
    span_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateReplayInputBody,
) -> Response[ErrorModel | ReplayDTO]:
    """Re-run a model step with edited input on a configured provider and compare the outcome with the
    original

     Omitted fields keep the step's recorded values. This calls the organisation's model provider and is
    billed by it.

    Args:
        trace_id (str):
        span_id (str):
        body (CreateReplayInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ReplayDTO]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        span_id=span_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trace_id: str,
    span_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateReplayInputBody,
) -> ErrorModel | ReplayDTO | None:
    """Re-run a model step with edited input on a configured provider and compare the outcome with the
    original

     Omitted fields keep the step's recorded values. This calls the organisation's model provider and is
    billed by it.

    Args:
        trace_id (str):
        span_id (str):
        body (CreateReplayInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ReplayDTO
    """

    return (
        await asyncio_detailed(
            trace_id=trace_id,
            span_id=span_id,
            client=client,
            body=body,
        )
    ).parsed
