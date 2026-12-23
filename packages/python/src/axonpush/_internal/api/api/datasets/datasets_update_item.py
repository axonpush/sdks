from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dataset_item_dto import DatasetItemDTO
from ...models.error_model import ErrorModel
from ...models.new_item import NewItem
from ...types import UNSET, Response


def _get_kwargs(
    dataset_id: str,
    item_id: str,
    *,
    body: NewItem,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/datasets/{dataset_id}/items/{item_id}".format(
            dataset_id=quote(str(dataset_id), safe=""),
            item_id=quote(str(item_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatasetItemDTO | ErrorModel:
    if response.is_success:
        response_200 = DatasetItemDTO.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DatasetItemDTO | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    dataset_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewItem,
) -> Response[DatasetItemDTO | ErrorModel]:
    """Edit an item, creating a new version

    Args:
        dataset_id (str):
        item_id (str):
        body (NewItem):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetItemDTO | ErrorModel]
    """

    kwargs = _get_kwargs(
        dataset_id=dataset_id,
        item_id=item_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dataset_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewItem,
) -> DatasetItemDTO | ErrorModel | None:
    """Edit an item, creating a new version

    Args:
        dataset_id (str):
        item_id (str):
        body (NewItem):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetItemDTO | ErrorModel
    """

    return sync_detailed(
        dataset_id=dataset_id,
        item_id=item_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    dataset_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewItem,
) -> Response[DatasetItemDTO | ErrorModel]:
    """Edit an item, creating a new version

    Args:
        dataset_id (str):
        item_id (str):
        body (NewItem):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetItemDTO | ErrorModel]
    """

    kwargs = _get_kwargs(
        dataset_id=dataset_id,
        item_id=item_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dataset_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: NewItem,
) -> DatasetItemDTO | ErrorModel | None:
    """Edit an item, creating a new version

    Args:
        dataset_id (str):
        item_id (str):
        body (NewItem):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetItemDTO | ErrorModel
    """

    return (
        await asyncio_detailed(
            dataset_id=dataset_id,
            item_id=item_id,
            client=client,
            body=body,
        )
    ).parsed
