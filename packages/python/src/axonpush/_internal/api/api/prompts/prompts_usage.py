from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.usage_output_body import UsageOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    prompt_id: str,
    *,
    days: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["days"] = days

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/prompts/{prompt_id}/usage".format(
            prompt_id=quote(str(prompt_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | UsageOutputBody:
    if response.is_success:
        response_200 = UsageOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | UsageOutputBody]:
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
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = UNSET,
) -> Response[ErrorModel | UsageOutputBody]:
    """How each version performed in traced spans

    Args:
        prompt_id (str):
        days (int | Unset): Window in days; default 7

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | UsageOutputBody]
    """

    kwargs = _get_kwargs(
        prompt_id=prompt_id,
        days=days,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    prompt_id: str,
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = UNSET,
) -> ErrorModel | UsageOutputBody | None:
    """How each version performed in traced spans

    Args:
        prompt_id (str):
        days (int | Unset): Window in days; default 7

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | UsageOutputBody
    """

    return sync_detailed(
        prompt_id=prompt_id,
        client=client,
        days=days,
    ).parsed


async def asyncio_detailed(
    prompt_id: str,
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = UNSET,
) -> Response[ErrorModel | UsageOutputBody]:
    """How each version performed in traced spans

    Args:
        prompt_id (str):
        days (int | Unset): Window in days; default 7

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | UsageOutputBody]
    """

    kwargs = _get_kwargs(
        prompt_id=prompt_id,
        days=days,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    prompt_id: str,
    *,
    client: AuthenticatedClient | Client,
    days: int | Unset = UNSET,
) -> ErrorModel | UsageOutputBody | None:
    """How each version performed in traced spans

    Args:
        prompt_id (str):
        days (int | Unset): Window in days; default 7

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | UsageOutputBody
    """

    return (
        await asyncio_detailed(
            prompt_id=prompt_id,
            client=client,
            days=days,
        )
    ).parsed
