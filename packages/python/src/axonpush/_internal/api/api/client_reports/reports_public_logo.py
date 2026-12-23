from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.reports_public_logo_kind import ReportsPublicLogoKind
from ...types import UNSET, Response, Unset


def _get_kwargs(
    token: str,
    *,
    kind: ReportsPublicLogoKind | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_kind: str | Unset = UNSET
    if not isinstance(kind, Unset):
        json_kind = kind.value

    params["kind"] = json_kind

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/public/reports/{token}/logo".format(
            token=quote(str(token), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | str:
    if response.is_success:
        response_200 = cast(str, response.json())
        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | str]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    kind: ReportsPublicLogoKind | Unset = UNSET,
) -> Response[ErrorModel | str]:
    """Get the studio or client logo of a shared report

    Args:
        token (str):
        kind (ReportsPublicLogoKind | Unset): studio (default) or the application's client logo

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | str]
    """

    kwargs = _get_kwargs(
        token=token,
        kind=kind,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    kind: ReportsPublicLogoKind | Unset = UNSET,
) -> ErrorModel | str | None:
    """Get the studio or client logo of a shared report

    Args:
        token (str):
        kind (ReportsPublicLogoKind | Unset): studio (default) or the application's client logo

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | str
    """

    return sync_detailed(
        token=token,
        client=client,
        kind=kind,
    ).parsed


async def asyncio_detailed(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    kind: ReportsPublicLogoKind | Unset = UNSET,
) -> Response[ErrorModel | str]:
    """Get the studio or client logo of a shared report

    Args:
        token (str):
        kind (ReportsPublicLogoKind | Unset): studio (default) or the application's client logo

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | str]
    """

    kwargs = _get_kwargs(
        token=token,
        kind=kind,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    token: str,
    *,
    client: AuthenticatedClient | Client,
    kind: ReportsPublicLogoKind | Unset = UNSET,
) -> ErrorModel | str | None:
    """Get the studio or client logo of a shared report

    Args:
        token (str):
        kind (ReportsPublicLogoKind | Unset): studio (default) or the application's client logo

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | str
    """

    return (
        await asyncio_detailed(
            token=token,
            client=client,
            kind=kind,
        )
    ).parsed
