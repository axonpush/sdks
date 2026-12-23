from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.prompt_version_dto import PromptVersionDTO
from ...types import UNSET, Response


def _get_kwargs(
    prompt_id: str,
    version: int,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/prompts/{prompt_id}/versions/{version}".format(
            prompt_id=quote(str(prompt_id), safe=""),
            version=quote(str(version), safe=""),
        ),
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
    prompt_id: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorModel | PromptVersionDTO]:
    """Get one version

    Args:
        prompt_id (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PromptVersionDTO]
    """

    kwargs = _get_kwargs(
        prompt_id=prompt_id,
        version=version,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    prompt_id: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorModel | PromptVersionDTO | None:
    """Get one version

    Args:
        prompt_id (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PromptVersionDTO
    """

    return sync_detailed(
        prompt_id=prompt_id,
        version=version,
        client=client,
    ).parsed


async def asyncio_detailed(
    prompt_id: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorModel | PromptVersionDTO]:
    """Get one version

    Args:
        prompt_id (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PromptVersionDTO]
    """

    kwargs = _get_kwargs(
        prompt_id=prompt_id,
        version=version,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    prompt_id: str,
    version: int,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorModel | PromptVersionDTO | None:
    """Get one version

    Args:
        prompt_id (str):
        version (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PromptVersionDTO
    """

    return (
        await asyncio_detailed(
            prompt_id=prompt_id,
            version=version,
            client=client,
        )
    ).parsed
