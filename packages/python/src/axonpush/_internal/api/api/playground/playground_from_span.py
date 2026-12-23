from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.playground_seed import PlaygroundSeed
from ...types import UNSET, Response


def _get_kwargs(
    *,
    trace_id: str,
    span_id: str,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["traceId"] = trace_id

    params["spanId"] = span_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/playground/from-span",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | PlaygroundSeed:
    if response.is_success:
        response_200 = PlaygroundSeed.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | PlaygroundSeed]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    trace_id: str,
    span_id: str,
) -> Response[ErrorModel | PlaygroundSeed]:
    """Open a model span's messages, model and parameters in the playground

    Args:
        trace_id (str):
        span_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlaygroundSeed]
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
    *,
    client: AuthenticatedClient | Client,
    trace_id: str,
    span_id: str,
) -> ErrorModel | PlaygroundSeed | None:
    """Open a model span's messages, model and parameters in the playground

    Args:
        trace_id (str):
        span_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlaygroundSeed
    """

    return sync_detailed(
        client=client,
        trace_id=trace_id,
        span_id=span_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    trace_id: str,
    span_id: str,
) -> Response[ErrorModel | PlaygroundSeed]:
    """Open a model span's messages, model and parameters in the playground

    Args:
        trace_id (str):
        span_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PlaygroundSeed]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        span_id=span_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    trace_id: str,
    span_id: str,
) -> ErrorModel | PlaygroundSeed | None:
    """Open a model span's messages, model and parameters in the playground

    Args:
        trace_id (str):
        span_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PlaygroundSeed
    """

    return (
        await asyncio_detailed(
            client=client,
            trace_id=trace_id,
            span_id=span_id,
        )
    ).parsed
