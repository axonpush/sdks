from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_replays_output_body import ListReplaysOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    trace_id: str,
    *,
    span_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["spanId"] = span_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/traces/{trace_id}/replays".format(
            trace_id=quote(str(trace_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | ListReplaysOutputBody:
    if response.is_success:
        response_200 = ListReplaysOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | ListReplaysOutputBody]:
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
    *,
    client: AuthenticatedClient | Client,
    span_id: str | Unset = UNSET,
) -> Response[ErrorModel | ListReplaysOutputBody]:
    """List the replays run from a trace's model steps, newest first

    Args:
        trace_id (str):
        span_id (str | Unset): Only replays of this span

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListReplaysOutputBody]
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
    *,
    client: AuthenticatedClient | Client,
    span_id: str | Unset = UNSET,
) -> ErrorModel | ListReplaysOutputBody | None:
    """List the replays run from a trace's model steps, newest first

    Args:
        trace_id (str):
        span_id (str | Unset): Only replays of this span

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListReplaysOutputBody
    """

    return sync_detailed(
        trace_id=trace_id,
        client=client,
        span_id=span_id,
    ).parsed


async def asyncio_detailed(
    trace_id: str,
    *,
    client: AuthenticatedClient | Client,
    span_id: str | Unset = UNSET,
) -> Response[ErrorModel | ListReplaysOutputBody]:
    """List the replays run from a trace's model steps, newest first

    Args:
        trace_id (str):
        span_id (str | Unset): Only replays of this span

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListReplaysOutputBody]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        span_id=span_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trace_id: str,
    *,
    client: AuthenticatedClient | Client,
    span_id: str | Unset = UNSET,
) -> ErrorModel | ListReplaysOutputBody | None:
    """List the replays run from a trace's model steps, newest first

    Args:
        trace_id (str):
        span_id (str | Unset): Only replays of this span

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListReplaysOutputBody
    """

    return (
        await asyncio_detailed(
            trace_id=trace_id,
            client=client,
            span_id=span_id,
        )
    ).parsed
