from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.deleted_output_body import DeletedOutputBody
from ...models.error_model import ErrorModel
from ...types import UNSET, Response


def _get_kwargs(
    override_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/model-prices/overrides/{override_id}".format(
            override_id=quote(str(override_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DeletedOutputBody | ErrorModel:
    if response.is_success:
        response_200 = DeletedOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DeletedOutputBody | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    override_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DeletedOutputBody | ErrorModel]:
    """Remove a price override

    Args:
        override_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeletedOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        override_id=override_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    override_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DeletedOutputBody | ErrorModel | None:
    """Remove a price override

    Args:
        override_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeletedOutputBody | ErrorModel
    """

    return sync_detailed(
        override_id=override_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    override_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DeletedOutputBody | ErrorModel]:
    """Remove a price override

    Args:
        override_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DeletedOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        override_id=override_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    override_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DeletedOutputBody | ErrorModel | None:
    """Remove a price override

    Args:
        override_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DeletedOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            override_id=override_id,
            client=client,
        )
    ).parsed
