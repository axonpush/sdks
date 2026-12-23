from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.directory_detail import DirectoryDetail
from ...models.directory_get_type import DirectoryGetType
from ...models.error_model import ErrorModel
from ...types import UNSET, Response


def _get_kwargs(
    type_: DirectoryGetType,
    id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/directory/{type_}/{id}".format(
            type_=quote(str(type_), safe=""),
            id=quote(str(id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DirectoryDetail | ErrorModel:
    if response.is_success:
        response_200 = DirectoryDetail.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DirectoryDetail | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    type_: DirectoryGetType,
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DirectoryDetail | ErrorModel]:
    """Read one directory record

     Returns the record's name, attributes, first and last sighting, and related records such as a user's
    company and agents.

    Args:
        type_ (DirectoryGetType):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectoryDetail | ErrorModel]
    """

    kwargs = _get_kwargs(
        type_=type_,
        id=id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    type_: DirectoryGetType,
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DirectoryDetail | ErrorModel | None:
    """Read one directory record

     Returns the record's name, attributes, first and last sighting, and related records such as a user's
    company and agents.

    Args:
        type_ (DirectoryGetType):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectoryDetail | ErrorModel
    """

    return sync_detailed(
        type_=type_,
        id=id,
        client=client,
    ).parsed


async def asyncio_detailed(
    type_: DirectoryGetType,
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DirectoryDetail | ErrorModel]:
    """Read one directory record

     Returns the record's name, attributes, first and last sighting, and related records such as a user's
    company and agents.

    Args:
        type_ (DirectoryGetType):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DirectoryDetail | ErrorModel]
    """

    kwargs = _get_kwargs(
        type_=type_,
        id=id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    type_: DirectoryGetType,
    id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DirectoryDetail | ErrorModel | None:
    """Read one directory record

     Returns the record's name, attributes, first and last sighting, and related records such as a user's
    company and agents.

    Args:
        type_ (DirectoryGetType):
        id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DirectoryDetail | ErrorModel
    """

    return (
        await asyncio_detailed(
            type_=type_,
            id=id,
            client=client,
        )
    ).parsed
