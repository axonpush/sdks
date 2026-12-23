from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.directory_resolve_input_body import DirectoryResolveInputBody
from ...models.directory_resolve_output_body import DirectoryResolveOutputBody
from ...models.error_model import ErrorModel
from ...types import UNSET, Response


def _get_kwargs(
    *,
    body: DirectoryResolveInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/directory/resolve",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DirectoryResolveOutputBody | ErrorModel:
    if response.is_success:
        response_200 = DirectoryResolveOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DirectoryResolveOutputBody | ErrorModel]:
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
    body: DirectoryResolveInputBody,
) -> Response[DirectoryResolveOutputBody | ErrorModel]:
    """Resolve ids to names

     Names users, companies, agents, threads, applications, mandates, apps, channels, environments,
    members, API keys, workspaces, workflows and the organisation. Unknown records come back with a null
    name. Names of people and emails need profiles:read on an API key.

    Args:
        body (DirectoryResolveInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectoryResolveOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: DirectoryResolveInputBody,
) -> DirectoryResolveOutputBody | ErrorModel | None:
    """Resolve ids to names

     Names users, companies, agents, threads, applications, mandates, apps, channels, environments,
    members, API keys, workspaces, workflows and the organisation. Unknown records come back with a null
    name. Names of people and emails need profiles:read on an API key.

    Args:
        body (DirectoryResolveInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectoryResolveOutputBody | ErrorModel
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: DirectoryResolveInputBody,
) -> Response[DirectoryResolveOutputBody | ErrorModel]:
    """Resolve ids to names

     Names users, companies, agents, threads, applications, mandates, apps, channels, environments,
    members, API keys, workspaces, workflows and the organisation. Unknown records come back with a null
    name. Names of people and emails need profiles:read on an API key.

    Args:
        body (DirectoryResolveInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectoryResolveOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: DirectoryResolveInputBody,
) -> DirectoryResolveOutputBody | ErrorModel | None:
    """Resolve ids to names

     Names users, companies, agents, threads, applications, mandates, apps, channels, environments,
    members, API keys, workspaces, workflows and the organisation. Unknown records come back with a null
    name. Names of people and emails need profiles:read on an API key.

    Args:
        body (DirectoryResolveInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectoryResolveOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
