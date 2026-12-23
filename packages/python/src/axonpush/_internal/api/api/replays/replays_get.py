from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.replay_dto import ReplayDTO
from ...types import UNSET, Response


def _get_kwargs(
    replay_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/replays/{replay_id}".format(
            replay_id=quote(str(replay_id), safe=""),
        ),
    }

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
    replay_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorModel | ReplayDTO]:
    """Get one replay and its comparison with the original step

    Args:
        replay_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ReplayDTO]
    """

    kwargs = _get_kwargs(
        replay_id=replay_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    replay_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorModel | ReplayDTO | None:
    """Get one replay and its comparison with the original step

    Args:
        replay_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ReplayDTO
    """

    return sync_detailed(
        replay_id=replay_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    replay_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorModel | ReplayDTO]:
    """Get one replay and its comparison with the original step

    Args:
        replay_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ReplayDTO]
    """

    kwargs = _get_kwargs(
        replay_id=replay_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    replay_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorModel | ReplayDTO | None:
    """Get one replay and its comparison with the original step

    Args:
        replay_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ReplayDTO
    """

    return (
        await asyncio_detailed(
            replay_id=replay_id,
            client=client,
        )
    ).parsed
