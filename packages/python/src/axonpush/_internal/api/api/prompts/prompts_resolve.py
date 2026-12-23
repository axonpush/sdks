from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.prompt_version_dto import PromptVersionDTO
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    name: str,
    label: str | Unset = UNSET,
    version: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["name"] = name

    params["label"] = label

    params["version"] = version

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/prompts/resolve",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | PromptVersionDTO:
    if response.is_success:
        response_200 = PromptVersionDTO.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | PromptVersionDTO]:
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
    name: str,
    label: str | Unset = UNSET,
    version: int | Unset = UNSET,
) -> Response[ErrorModel | PromptVersionDTO]:
    """Fetch a prompt version by name and label or version, for SDKs

    Args:
        name (str):
        label (str | Unset): Defaults to production, then the latest version
        version (int | Unset): A version number; overrides label

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PromptVersionDTO]
    """

    kwargs = _get_kwargs(
        name=name,
        label=label,
        version=version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    name: str,
    label: str | Unset = UNSET,
    version: int | Unset = UNSET,
) -> ErrorModel | PromptVersionDTO | None:
    """Fetch a prompt version by name and label or version, for SDKs

    Args:
        name (str):
        label (str | Unset): Defaults to production, then the latest version
        version (int | Unset): A version number; overrides label

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PromptVersionDTO
    """

    return sync_detailed(
        client=client,
        name=name,
        label=label,
        version=version,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    name: str,
    label: str | Unset = UNSET,
    version: int | Unset = UNSET,
) -> Response[ErrorModel | PromptVersionDTO]:
    """Fetch a prompt version by name and label or version, for SDKs

    Args:
        name (str):
        label (str | Unset): Defaults to production, then the latest version
        version (int | Unset): A version number; overrides label

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PromptVersionDTO]
    """

    kwargs = _get_kwargs(
        name=name,
        label=label,
        version=version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    name: str,
    label: str | Unset = UNSET,
    version: int | Unset = UNSET,
) -> ErrorModel | PromptVersionDTO | None:
    """Fetch a prompt version by name and label or version, for SDKs

    Args:
        name (str):
        label (str | Unset): Defaults to production, then the latest version
        version (int | Unset): A version number; overrides label

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PromptVersionDTO
    """

    return (
        await asyncio_detailed(
            client=client,
            name=name,
            label=label,
            version=version,
        )
    ).parsed
