from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.replay_source import ReplaySource
from ...types import UNSET, Response


def _get_kwargs(
    trace_id: str,
    span_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/traces/{trace_id}/spans/{span_id}/replay-source".format(
            trace_id=quote(str(trace_id), safe=""),
            span_id=quote(str(span_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | ReplaySource:
    if response.is_success:
        response_200 = ReplaySource.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | ReplaySource]:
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
) -> Response[ErrorModel | ReplaySource]:
    """Read a model step as an editable replay request: model, system instructions, messages, tools,
    parameters and the original output

    Args:
        trace_id (str):
        span_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ReplaySource]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        span_id=span_id,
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
) -> ErrorModel | ReplaySource | None:
    """Read a model step as an editable replay request: model, system instructions, messages, tools,
    parameters and the original output

    Args:
        trace_id (str):
        span_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ReplaySource
    """

    return sync_detailed(
        trace_id=trace_id,
        span_id=span_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    trace_id: str,
    span_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorModel | ReplaySource]:
    """Read a model step as an editable replay request: model, system instructions, messages, tools,
    parameters and the original output

    Args:
        trace_id (str):
        span_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ReplaySource]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        span_id=span_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trace_id: str,
    span_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorModel | ReplaySource | None:
    """Read a model step as an editable replay request: model, system instructions, messages, tools,
    parameters and the original output

    Args:
        trace_id (str):
        span_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ReplaySource
    """

    return (
        await asyncio_detailed(
            trace_id=trace_id,
            span_id=span_id,
            client=client,
        )
    ).parsed
