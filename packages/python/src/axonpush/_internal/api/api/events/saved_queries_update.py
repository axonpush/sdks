from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.saved_query_dto import SavedQueryDTO
from ...models.update_saved_query_input_body import UpdateSavedQueryInputBody
from ...types import UNSET, Response


def _get_kwargs(
    query_id: str,
    *,
    body: UpdateSavedQueryInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/saved-queries/{query_id}".format(
            query_id=quote(str(query_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | SavedQueryDTO:
    if response.is_success:
        response_200 = SavedQueryDTO.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | SavedQueryDTO]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    query_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSavedQueryInputBody,
) -> Response[ErrorModel | SavedQueryDTO]:
    """Change a saved SQL query you wrote

    Args:
        query_id (str):
        body (UpdateSavedQueryInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SavedQueryDTO]
    """

    kwargs = _get_kwargs(
        query_id=query_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    query_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSavedQueryInputBody,
) -> ErrorModel | SavedQueryDTO | None:
    """Change a saved SQL query you wrote

    Args:
        query_id (str):
        body (UpdateSavedQueryInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SavedQueryDTO
    """

    return sync_detailed(
        query_id=query_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    query_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSavedQueryInputBody,
) -> Response[ErrorModel | SavedQueryDTO]:
    """Change a saved SQL query you wrote

    Args:
        query_id (str):
        body (UpdateSavedQueryInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | SavedQueryDTO]
    """

    kwargs = _get_kwargs(
        query_id=query_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    query_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateSavedQueryInputBody,
) -> ErrorModel | SavedQueryDTO | None:
    """Change a saved SQL query you wrote

    Args:
        query_id (str):
        body (UpdateSavedQueryInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | SavedQueryDTO
    """

    return (
        await asyncio_detailed(
            query_id=query_id,
            client=client,
            body=body,
        )
    ).parsed
