from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dataset_export_run_detail_dto import DatasetExportRunDetailDTO
from ...models.error_model import ErrorModel
from ...types import UNSET, Response


def _get_kwargs(
    export_id: str,
    run_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/dataset-exports/{export_id}/runs/{run_id}".format(
            export_id=quote(str(export_id), safe=""),
            run_id=quote(str(run_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatasetExportRunDetailDTO | ErrorModel:
    if response.is_success:
        response_200 = DatasetExportRunDetailDTO.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DatasetExportRunDetailDTO | ErrorModel]:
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
    run_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DatasetExportRunDetailDTO | ErrorModel]:
    """Get a run with its files, deliveries and manifest

    Args:
        export_id (str):
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetExportRunDetailDTO | ErrorModel]
    """

    kwargs = _get_kwargs(
        export_id=export_id,
        run_id=run_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    export_id: str,
    run_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DatasetExportRunDetailDTO | ErrorModel | None:
    """Get a run with its files, deliveries and manifest

    Args:
        export_id (str):
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetExportRunDetailDTO | ErrorModel
    """

    return sync_detailed(
        export_id=export_id,
        run_id=run_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    export_id: str,
    run_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[DatasetExportRunDetailDTO | ErrorModel]:
    """Get a run with its files, deliveries and manifest

    Args:
        export_id (str):
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetExportRunDetailDTO | ErrorModel]
    """

    kwargs = _get_kwargs(
        export_id=export_id,
        run_id=run_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    export_id: str,
    run_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> DatasetExportRunDetailDTO | ErrorModel | None:
    """Get a run with its files, deliveries and manifest

    Args:
        export_id (str):
        run_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetExportRunDetailDTO | ErrorModel
    """

    return (
        await asyncio_detailed(
            export_id=export_id,
            run_id=run_id,
            client=client,
        )
    ).parsed
