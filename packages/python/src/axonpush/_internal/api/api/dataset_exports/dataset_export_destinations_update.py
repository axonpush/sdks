from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dataset_export_destination_dto import DatasetExportDestinationDTO
from ...models.error_model import ErrorModel
from ...models.update_destination_input_body import UpdateDestinationInputBody
from ...types import UNSET, Response


def _get_kwargs(
    destination_id: str,
    *,
    body: UpdateDestinationInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/dataset-export-destinations/{destination_id}".format(
            destination_id=quote(str(destination_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> DatasetExportDestinationDTO | ErrorModel:
    if response.is_success:
        response_200 = DatasetExportDestinationDTO.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[DatasetExportDestinationDTO | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    destination_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDestinationInputBody,
) -> Response[DatasetExportDestinationDTO | ErrorModel]:
    """Change a destination or replace its secret

    Args:
        destination_id (str):
        body (UpdateDestinationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetExportDestinationDTO | ErrorModel]
    """

    kwargs = _get_kwargs(
        destination_id=destination_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    destination_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDestinationInputBody,
) -> DatasetExportDestinationDTO | ErrorModel | None:
    """Change a destination or replace its secret

    Args:
        destination_id (str):
        body (UpdateDestinationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetExportDestinationDTO | ErrorModel
    """

    return sync_detailed(
        destination_id=destination_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    destination_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDestinationInputBody,
) -> Response[DatasetExportDestinationDTO | ErrorModel]:
    """Change a destination or replace its secret

    Args:
        destination_id (str):
        body (UpdateDestinationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DatasetExportDestinationDTO | ErrorModel]
    """

    kwargs = _get_kwargs(
        destination_id=destination_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    destination_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDestinationInputBody,
) -> DatasetExportDestinationDTO | ErrorModel | None:
    """Change a destination or replace its secret

    Args:
        destination_id (str):
        body (UpdateDestinationInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DatasetExportDestinationDTO | ErrorModel
    """

    return (
        await asyncio_detailed(
            destination_id=destination_id,
            client=client,
            body=body,
        )
    ).parsed
