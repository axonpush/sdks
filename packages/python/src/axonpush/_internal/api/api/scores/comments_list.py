from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.comments_output_body import CommentsOutputBody
from ...models.error_model import ErrorModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    trace_id: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["traceId"] = trace_id

    params["sessionId"] = session_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/comments",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CommentsOutputBody | ErrorModel:
    if response.is_success:
        response_200 = CommentsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CommentsOutputBody | ErrorModel]:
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
    trace_id: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
) -> Response[CommentsOutputBody | ErrorModel]:
    """List comments on a trace or session

    Args:
        trace_id (str | Unset):
        session_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommentsOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        session_id=session_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    trace_id: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
) -> CommentsOutputBody | ErrorModel | None:
    """List comments on a trace or session

    Args:
        trace_id (str | Unset):
        session_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommentsOutputBody | ErrorModel
    """

    return sync_detailed(
        client=client,
        trace_id=trace_id,
        session_id=session_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    trace_id: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
) -> Response[CommentsOutputBody | ErrorModel]:
    """List comments on a trace or session

    Args:
        trace_id (str | Unset):
        session_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CommentsOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        session_id=session_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    trace_id: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
) -> CommentsOutputBody | ErrorModel | None:
    """List comments on a trace or session

    Args:
        trace_id (str | Unset):
        session_id (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CommentsOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            client=client,
            trace_id=trace_id,
            session_id=session_id,
        )
    ).parsed
