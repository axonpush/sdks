from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dataset_export_body import DatasetExportBody
from ...models.dataset_export_dto import DatasetExportDTO
from ...models.error_model import ErrorModel
from ...types import UNSET, Response


def _get_kwargs(
    export_id: str,
    *,
    body: DatasetExportBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/dataset-exports/{export_id}".format(
            export_id=quote(str(export_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatasetExportDTO | ErrorModel:
    if response.is_success:
        response_200 = DatasetExportDTO.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DatasetExportDTO | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    export_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DatasetExportBody,
) -> Response[DatasetExportDTO | ErrorModel]:
    """Replace a dataset export's definition

    Args:
        export_id (str):
        body (DatasetExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetExportDTO | ErrorModel]
    """

    kwargs = _get_kwargs(
        export_id=export_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    export_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DatasetExportBody,
) -> DatasetExportDTO | ErrorModel | None:
    """Replace a dataset export's definition

    Args:
        export_id (str):
        body (DatasetExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetExportDTO | ErrorModel
    """

    return sync_detailed(
        export_id=export_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    export_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DatasetExportBody,
) -> Response[DatasetExportDTO | ErrorModel]:
    """Replace a dataset export's definition

    Args:
        export_id (str):
        body (DatasetExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetExportDTO | ErrorModel]
    """

    kwargs = _get_kwargs(
        export_id=export_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    export_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: DatasetExportBody,
) -> DatasetExportDTO | ErrorModel | None:
    """Replace a dataset export's definition

    Args:
        export_id (str):
        body (DatasetExportBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetExportDTO | ErrorModel
    """

    return (
        await asyncio_detailed(
            export_id=export_id,
            client=client,
            body=body,
        )
    ).parsed
