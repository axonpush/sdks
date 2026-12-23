from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.content_search_output_body import ContentSearchOutputBody
from ...models.error_model import ErrorModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    q: str,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["q"] = q

    params["since"] = since

    params["until"] = until

    params["limit"] = limit

    json_app: list[str] | None | Unset
    if isinstance(app, Unset):
        json_app = UNSET
    elif isinstance(app, list):
        json_app = app

    else:
        json_app = app
    params["app"] = json_app

    json_environment: list[str] | None | Unset
    if isinstance(environment, Unset):
        json_environment = UNSET
    elif isinstance(environment, list):
        json_environment = environment

    else:
        json_environment = environment
    params["environment"] = json_environment

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/search/content",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ContentSearchOutputBody | ErrorModel:
    if response.is_success:
        response_200 = ContentSearchOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ContentSearchOutputBody | ErrorModel]:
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
    q: str,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
) -> Response[ContentSearchOutputBody | ErrorModel]:
    """Find spans whose prompts, outputs, tool arguments or results contain a text

    Args:
        q (str): Text to find in prompts, outputs, tool arguments and results (case-insensitive)
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now
        limit (int | Unset): Max matches (default 50)
        app (list[str] | None | Unset):
        environment (list[str] | None | Unset): Environment slugs or ids

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentSearchOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        q=q,
        since=since,
        until=until,
        limit=limit,
        app=app,
        environment=environment,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    q: str,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
) -> ContentSearchOutputBody | ErrorModel | None:
    """Find spans whose prompts, outputs, tool arguments or results contain a text

    Args:
        q (str): Text to find in prompts, outputs, tool arguments and results (case-insensitive)
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now
        limit (int | Unset): Max matches (default 50)
        app (list[str] | None | Unset):
        environment (list[str] | None | Unset): Environment slugs or ids

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentSearchOutputBody | ErrorModel
    """

    return sync_detailed(
        client=client,
        q=q,
        since=since,
        until=until,
        limit=limit,
        app=app,
        environment=environment,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    q: str,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
) -> Response[ContentSearchOutputBody | ErrorModel]:
    """Find spans whose prompts, outputs, tool arguments or results contain a text

    Args:
        q (str): Text to find in prompts, outputs, tool arguments and results (case-insensitive)
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now
        limit (int | Unset): Max matches (default 50)
        app (list[str] | None | Unset):
        environment (list[str] | None | Unset): Environment slugs or ids

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ContentSearchOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        q=q,
        since=since,
        until=until,
        limit=limit,
        app=app,
        environment=environment,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    q: str,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
) -> ContentSearchOutputBody | ErrorModel | None:
    """Find spans whose prompts, outputs, tool arguments or results contain a text

    Args:
        q (str): Text to find in prompts, outputs, tool arguments and results (case-insensitive)
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now
        limit (int | Unset): Max matches (default 50)
        app (list[str] | None | Unset):
        environment (list[str] | None | Unset): Environment slugs or ids

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ContentSearchOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            client=client,
            q=q,
            since=since,
            until=until,
            limit=limit,
            app=app,
            environment=environment,
        )
    ).parsed
