from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.insights_list_kind import InsightsListKind
from ...models.list_insights_output_body import ListInsightsOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    status: str | Unset = UNSET,
    kind: InsightsListKind | Unset = UNSET,
    environment: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["status"] = status

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind.value

    params["kind"] = json_kind

    params["environment"] = environment

    params["limit"] = limit

    params["offset"] = offset

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/insights",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | ListInsightsOutputBody:
    if response.is_success:
        response_200 = ListInsightsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | ListInsightsOutputBody]:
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
    status: str | Unset = UNSET,
    kind: InsightsListKind | Unset = UNSET,
    environment: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[ErrorModel | ListInsightsOutputBody]:
    """List insights: recurring cost and reliability problems found in traces

    Args:
        status (str | Unset): Comma-separated statuses; default open,acknowledged. Use all for
            every status
        kind (InsightsListKind | Unset):
        environment (str | Unset): Environment id or slug
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListInsightsOutputBody]
    """

    kwargs = _get_kwargs(
        status=status,
        kind=kind,
        environment=environment,
        limit=limit,
        offset=offset,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    kind: InsightsListKind | Unset = UNSET,
    environment: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> ErrorModel | ListInsightsOutputBody | None:
    """List insights: recurring cost and reliability problems found in traces

    Args:
        status (str | Unset): Comma-separated statuses; default open,acknowledged. Use all for
            every status
        kind (InsightsListKind | Unset):
        environment (str | Unset): Environment id or slug
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListInsightsOutputBody
    """

    return sync_detailed(
        client=client,
        status=status,
        kind=kind,
        environment=environment,
        limit=limit,
        offset=offset,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    kind: InsightsListKind | Unset = UNSET,
    environment: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> Response[ErrorModel | ListInsightsOutputBody]:
    """List insights: recurring cost and reliability problems found in traces

    Args:
        status (str | Unset): Comma-separated statuses; default open,acknowledged. Use all for
            every status
        kind (InsightsListKind | Unset):
        environment (str | Unset): Environment id or slug
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListInsightsOutputBody]
    """

    kwargs = _get_kwargs(
        status=status,
        kind=kind,
        environment=environment,
        limit=limit,
        offset=offset,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    status: str | Unset = UNSET,
    kind: InsightsListKind | Unset = UNSET,
    environment: str | Unset = UNSET,
    limit: int | Unset = 50,
    offset: int | Unset = 0,
) -> ErrorModel | ListInsightsOutputBody | None:
    """List insights: recurring cost and reliability problems found in traces

    Args:
        status (str | Unset): Comma-separated statuses; default open,acknowledged. Use all for
            every status
        kind (InsightsListKind | Unset):
        environment (str | Unset): Environment id or slug
        limit (int | Unset):  Default: 50.
        offset (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListInsightsOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            status=status,
            kind=kind,
            environment=environment,
            limit=limit,
            offset=offset,
        )
    ).parsed
