from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_saved_views_output_body import ListSavedViewsOutputBody
from ...models.saved_views_list_scope import SavedViewsListScope
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    scope: SavedViewsListScope | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_scope: str | Unset = UNSET
    if not isinstance(scope, Unset):
        json_scope = scope.value

    params["scope"] = json_scope

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/saved-views",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | ListSavedViewsOutputBody:
    if response.is_success:
        response_200 = ListSavedViewsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | ListSavedViewsOutputBody]:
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
    scope: SavedViewsListScope | Unset = UNSET,
) -> Response[ErrorModel | ListSavedViewsOutputBody]:
    """List the saved views the caller can use

    Args:
        scope (SavedViewsListScope | Unset): Only views of this scope

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListSavedViewsOutputBody]
    """

    kwargs = _get_kwargs(
        scope=scope,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    scope: SavedViewsListScope | Unset = UNSET,
) -> ErrorModel | ListSavedViewsOutputBody | None:
    """List the saved views the caller can use

    Args:
        scope (SavedViewsListScope | Unset): Only views of this scope

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListSavedViewsOutputBody
    """

    return sync_detailed(
        client=client,
        scope=scope,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    scope: SavedViewsListScope | Unset = UNSET,
) -> Response[ErrorModel | ListSavedViewsOutputBody]:
    """List the saved views the caller can use

    Args:
        scope (SavedViewsListScope | Unset): Only views of this scope

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListSavedViewsOutputBody]
    """

    kwargs = _get_kwargs(
        scope=scope,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    scope: SavedViewsListScope | Unset = UNSET,
) -> ErrorModel | ListSavedViewsOutputBody | None:
    """List the saved views the caller can use

    Args:
        scope (SavedViewsListScope | Unset): Only views of this scope

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListSavedViewsOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            scope=scope,
        )
    ).parsed
