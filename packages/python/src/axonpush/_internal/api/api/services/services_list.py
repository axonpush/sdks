from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.list_services_output_body import ListServicesOutputBody
from ...models.services_list_window import ServicesListWindow
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    environment_id: str | Unset = UNSET,
    app: str | Unset = UNSET,
    window: ServicesListWindow | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["environmentId"] = environment_id

    params["app"] = app

    json_window: str | Unset = UNSET
    if not isinstance(window, Unset):
        json_window = window.value

    params["window"] = json_window

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/services",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | ListServicesOutputBody:
    if response.is_success:
        response_200 = ListServicesOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | ListServicesOutputBody]:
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
    environment_id: str | Unset = UNSET,
    app: str | Unset = UNSET,
    window: ServicesListWindow | Unset = UNSET,
) -> Response[ErrorModel | ListServicesOutputBody]:
    """List every service that sent something in the window, with when it was last heard from, how steadily
    it reports and its latest release

    Args:
        environment_id (str | Unset): Environment slug or id
        app (str | Unset): App id
        window (ServicesListWindow | Unset): Look-back window (default 7d)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListServicesOutputBody]
    """

    kwargs = _get_kwargs(
        environment_id=environment_id,
        app=app,
        window=window,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    environment_id: str | Unset = UNSET,
    app: str | Unset = UNSET,
    window: ServicesListWindow | Unset = UNSET,
) -> ErrorModel | ListServicesOutputBody | None:
    """List every service that sent something in the window, with when it was last heard from, how steadily
    it reports and its latest release

    Args:
        environment_id (str | Unset): Environment slug or id
        app (str | Unset): App id
        window (ServicesListWindow | Unset): Look-back window (default 7d)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListServicesOutputBody
    """

    return sync_detailed(
        client=client,
        environment_id=environment_id,
        app=app,
        window=window,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    environment_id: str | Unset = UNSET,
    app: str | Unset = UNSET,
    window: ServicesListWindow | Unset = UNSET,
) -> Response[ErrorModel | ListServicesOutputBody]:
    """List every service that sent something in the window, with when it was last heard from, how steadily
    it reports and its latest release

    Args:
        environment_id (str | Unset): Environment slug or id
        app (str | Unset): App id
        window (ServicesListWindow | Unset): Look-back window (default 7d)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ListServicesOutputBody]
    """

    kwargs = _get_kwargs(
        environment_id=environment_id,
        app=app,
        window=window,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    environment_id: str | Unset = UNSET,
    app: str | Unset = UNSET,
    window: ServicesListWindow | Unset = UNSET,
) -> ErrorModel | ListServicesOutputBody | None:
    """List every service that sent something in the window, with when it was last heard from, how steadily
    it reports and its latest release

    Args:
        environment_id (str | Unset): Environment slug or id
        app (str | Unset): App id
        window (ServicesListWindow | Unset): Look-back window (default 7d)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ListServicesOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            environment_id=environment_id,
            app=app,
            window=window,
        )
    ).parsed
