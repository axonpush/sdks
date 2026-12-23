from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.cache_dto import CacheDTO
from ...models.error_model import ErrorModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    environment: str | Unset = UNSET,
    app: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["since"] = since

    params["until"] = until

    params["environment"] = environment

    params["app"] = app

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/spend/cache",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CacheDTO | ErrorModel:
    if response.is_success:
        response_200 = CacheDTO.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CacheDTO | ErrorModel]:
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
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    environment: str | Unset = UNSET,
    app: str | Unset = UNSET,
) -> Response[CacheDTO | ErrorModel]:
    """Prompt cache efficiency by model

    Args:
        since (str | Unset): Window start (RFC3339); default 24h before until
        until (str | Unset): Window end (RFC3339); default now
        environment (str | Unset): Environment id or slug
        app (str | Unset): App id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CacheDTO | ErrorModel]
    """

    kwargs = _get_kwargs(
        since=since,
        until=until,
        environment=environment,
        app=app,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    environment: str | Unset = UNSET,
    app: str | Unset = UNSET,
) -> CacheDTO | ErrorModel | None:
    """Prompt cache efficiency by model

    Args:
        since (str | Unset): Window start (RFC3339); default 24h before until
        until (str | Unset): Window end (RFC3339); default now
        environment (str | Unset): Environment id or slug
        app (str | Unset): App id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CacheDTO | ErrorModel
    """

    return sync_detailed(
        client=client,
        since=since,
        until=until,
        environment=environment,
        app=app,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    environment: str | Unset = UNSET,
    app: str | Unset = UNSET,
) -> Response[CacheDTO | ErrorModel]:
    """Prompt cache efficiency by model

    Args:
        since (str | Unset): Window start (RFC3339); default 24h before until
        until (str | Unset): Window end (RFC3339); default now
        environment (str | Unset): Environment id or slug
        app (str | Unset): App id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CacheDTO | ErrorModel]
    """

    kwargs = _get_kwargs(
        since=since,
        until=until,
        environment=environment,
        app=app,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    environment: str | Unset = UNSET,
    app: str | Unset = UNSET,
) -> CacheDTO | ErrorModel | None:
    """Prompt cache efficiency by model

    Args:
        since (str | Unset): Window start (RFC3339); default 24h before until
        until (str | Unset): Window end (RFC3339); default now
        environment (str | Unset): Environment id or slug
        app (str | Unset): App id

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CacheDTO | ErrorModel
    """

    return (
        await asyncio_detailed(
            client=client,
            since=since,
            until=until,
            environment=environment,
            app=app,
        )
    ).parsed
