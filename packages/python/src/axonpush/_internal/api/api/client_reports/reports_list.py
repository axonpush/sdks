from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_reports_output_body import ListReportsOutputBody
from ...models.reports_list_status import ReportsListStatus
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    app_id: str | Unset = UNSET,
    status: ReportsListStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["appId"] = app_id

    json_status: str | Unset = UNSET
    if not isinstance(status, Unset):
        json_status = status.value

    params["status"] = json_status

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/reports",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | ListReportsOutputBody:
    if response.is_success:
        response_200 = ListReportsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | ListReportsOutputBody]:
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
    app_id: str | Unset = UNSET,
    status: ReportsListStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ErrorModel | ListReportsOutputBody]:
    """List client reports; client members see sent reports of their applications

    Args:
        app_id (str | Unset): Only this application's reports
        status (ReportsListStatus | Unset): Only reports in this status
        limit (int | Unset): Default 50

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListReportsOutputBody]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        status=status,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    app_id: str | Unset = UNSET,
    status: ReportsListStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ErrorModel | ListReportsOutputBody | None:
    """List client reports; client members see sent reports of their applications

    Args:
        app_id (str | Unset): Only this application's reports
        status (ReportsListStatus | Unset): Only reports in this status
        limit (int | Unset): Default 50

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListReportsOutputBody
    """

    return sync_detailed(
        client=client,
        app_id=app_id,
        status=status,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    app_id: str | Unset = UNSET,
    status: ReportsListStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ErrorModel | ListReportsOutputBody]:
    """List client reports; client members see sent reports of their applications

    Args:
        app_id (str | Unset): Only this application's reports
        status (ReportsListStatus | Unset): Only reports in this status
        limit (int | Unset): Default 50

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListReportsOutputBody]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        status=status,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    app_id: str | Unset = UNSET,
    status: ReportsListStatus | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ErrorModel | ListReportsOutputBody | None:
    """List client reports; client members see sent reports of their applications

    Args:
        app_id (str | Unset): Only this application's reports
        status (ReportsListStatus | Unset): Only reports in this status
        limit (int | Unset): Default 50

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListReportsOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            app_id=app_id,
            status=status,
            limit=limit,
        )
    ).parsed
