from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dataset_export_erasure import DatasetExportErasure
from ...models.error_model import ErrorModel
from ...types import UNSET, Response


def _get_kwargs(
    subject_type: str,
    subject_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/dataset-exports/subjects/{subject_type}/{subject_id}".format(
            subject_type=quote(str(subject_type), safe=""),
            subject_id=quote(str(subject_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatasetExportErasure | ErrorModel:
    if response.is_success:
        response_200 = DatasetExportErasure.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DatasetExportErasure | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    subject_type: str,
    subject_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DatasetExportErasure | ErrorModel]:
    """Erase a data subject's records from written exports and keep them out of pending and later runs

    Args:
        subject_type (str):
        subject_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetExportErasure | ErrorModel]
    """

    kwargs = _get_kwargs(
        subject_type=subject_type,
        subject_id=subject_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    subject_type: str,
    subject_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DatasetExportErasure | ErrorModel | None:
    """Erase a data subject's records from written exports and keep them out of pending and later runs

    Args:
        subject_type (str):
        subject_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetExportErasure | ErrorModel
    """

    return sync_detailed(
        subject_type=subject_type,
        subject_id=subject_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    subject_type: str,
    subject_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DatasetExportErasure | ErrorModel]:
    """Erase a data subject's records from written exports and keep them out of pending and later runs

    Args:
        subject_type (str):
        subject_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetExportErasure | ErrorModel]
    """

    kwargs = _get_kwargs(
        subject_type=subject_type,
        subject_id=subject_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    subject_type: str,
    subject_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DatasetExportErasure | ErrorModel | None:
    """Erase a data subject's records from written exports and keep them out of pending and later runs

    Args:
        subject_type (str):
        subject_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetExportErasure | ErrorModel
    """

    return (
        await asyncio_detailed(
            subject_type=subject_type,
            subject_id=subject_id,
            client=client,
        )
    ).parsed
