from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dataset_items_output_body import DatasetItemsOutputBody
from ...models.error_model import ErrorModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    dataset_id: str,
    *,
    version: int | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["version"] = version

    params["q"] = q

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/datasets/{dataset_id}/items".format(
            dataset_id=quote(str(dataset_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatasetItemsOutputBody | ErrorModel:
    if response.is_success:
        response_200 = DatasetItemsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DatasetItemsOutputBody | ErrorModel]:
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
    *,
    client: AuthenticatedClient | Client,
    version: int | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> Response[DatasetItemsOutputBody | ErrorModel]:
    """List a dataset's items at a version

    Args:
        dataset_id (str):
        version (int | Unset): Read a past version; 0 means the latest
        q (str | Unset): Substring match over input and expected output
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetItemsOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        dataset_id=dataset_id,
        version=version,
        q=q,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dataset_id: str,
    *,
    client: AuthenticatedClient | Client,
    version: int | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> DatasetItemsOutputBody | ErrorModel | None:
    """List a dataset's items at a version

    Args:
        dataset_id (str):
        version (int | Unset): Read a past version; 0 means the latest
        q (str | Unset): Substring match over input and expected output
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetItemsOutputBody | ErrorModel
    """

    return sync_detailed(
        dataset_id=dataset_id,
        client=client,
        version=version,
        q=q,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    dataset_id: str,
    *,
    client: AuthenticatedClient | Client,
    version: int | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> Response[DatasetItemsOutputBody | ErrorModel]:
    """List a dataset's items at a version

    Args:
        dataset_id (str):
        version (int | Unset): Read a past version; 0 means the latest
        q (str | Unset): Substring match over input and expected output
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetItemsOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        dataset_id=dataset_id,
        version=version,
        q=q,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dataset_id: str,
    *,
    client: AuthenticatedClient | Client,
    version: int | Unset = UNSET,
    q: str | Unset = UNSET,
    limit: int | Unset = UNSET,
    offset: int | Unset = UNSET,
) -> DatasetItemsOutputBody | ErrorModel | None:
    """List a dataset's items at a version

    Args:
        dataset_id (str):
        version (int | Unset): Read a past version; 0 means the latest
        q (str | Unset): Substring match over input and expected output
        limit (int | Unset):
        offset (int | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetItemsOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            dataset_id=dataset_id,
            client=client,
            version=version,
            q=q,
            limit=limit,
            offset=offset,
        )
    ).parsed
