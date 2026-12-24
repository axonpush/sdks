from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.home import Home
from ...models.home_get_window import HomeGetWindow
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    environment: str | Unset = UNSET,
    app_id: str | Unset = UNSET,
    window: HomeGetWindow | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["environment"] = environment

    params["appId"] = app_id

    json_window: str | Unset = UNSET
    if not isinstance(window, Unset):
        json_window = window.value

    params["window"] = json_window

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/home",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | Home:
    if response.is_success:
        response_200 = Home.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | Home]:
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
    environment: str | Unset = UNSET,
    app_id: str | Unset = UNSET,
    window: HomeGetWindow | Unset = UNSET,
) -> Response[ErrorModel | Home]:
    """Start here: what needs attention now, latest release, work by outcome and traffic

     Call this first. attention lists failing jobs, missed commitments, silent services, new issues,
    fired alerts and lost telemetry, worst first; each row's open names the operation and arguments that
    show it in full. An empty list means nothing needs anyone only while hidden and unavailable are
    empty too. lastDataAt says when data last arrived.

    Args:
        environment (str | Unset): Environment slug or id, or all. When omitted: the environment
            marked production once it has received data, otherwise all
        app_id (str | Unset): Confine to one application
        window (HomeGetWindow | Unset): Look-back window for new issues, loss, work and traffic
            (default 24h). Failing jobs are judged over 7 days

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Home]
    """

    kwargs = _get_kwargs(
        environment=environment,
        app_id=app_id,
        window=window,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    environment: str | Unset = UNSET,
    app_id: str | Unset = UNSET,
    window: HomeGetWindow | Unset = UNSET,
) -> ErrorModel | Home | None:
    """Start here: what needs attention now, latest release, work by outcome and traffic

     Call this first. attention lists failing jobs, missed commitments, silent services, new issues,
    fired alerts and lost telemetry, worst first; each row's open names the operation and arguments that
    show it in full. An empty list means nothing needs anyone only while hidden and unavailable are
    empty too. lastDataAt says when data last arrived.

    Args:
        environment (str | Unset): Environment slug or id, or all. When omitted: the environment
            marked production once it has received data, otherwise all
        app_id (str | Unset): Confine to one application
        window (HomeGetWindow | Unset): Look-back window for new issues, loss, work and traffic
            (default 24h). Failing jobs are judged over 7 days

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Home
    """

    return sync_detailed(
        client=client,
        environment=environment,
        app_id=app_id,
        window=window,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    environment: str | Unset = UNSET,
    app_id: str | Unset = UNSET,
    window: HomeGetWindow | Unset = UNSET,
) -> Response[ErrorModel | Home]:
    """Start here: what needs attention now, latest release, work by outcome and traffic

     Call this first. attention lists failing jobs, missed commitments, silent services, new issues,
    fired alerts and lost telemetry, worst first; each row's open names the operation and arguments that
    show it in full. An empty list means nothing needs anyone only while hidden and unavailable are
    empty too. lastDataAt says when data last arrived.

    Args:
        environment (str | Unset): Environment slug or id, or all. When omitted: the environment
            marked production once it has received data, otherwise all
        app_id (str | Unset): Confine to one application
        window (HomeGetWindow | Unset): Look-back window for new issues, loss, work and traffic
            (default 24h). Failing jobs are judged over 7 days

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | Home]
    """

    kwargs = _get_kwargs(
        environment=environment,
        app_id=app_id,
        window=window,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    environment: str | Unset = UNSET,
    app_id: str | Unset = UNSET,
    window: HomeGetWindow | Unset = UNSET,
) -> ErrorModel | Home | None:
    """Start here: what needs attention now, latest release, work by outcome and traffic

     Call this first. attention lists failing jobs, missed commitments, silent services, new issues,
    fired alerts and lost telemetry, worst first; each row's open names the operation and arguments that
    show it in full. An empty list means nothing needs anyone only while hidden and unavailable are
    empty too. lastDataAt says when data last arrived.

    Args:
        environment (str | Unset): Environment slug or id, or all. When omitted: the environment
            marked production once it has received data, otherwise all
        app_id (str | Unset): Confine to one application
        window (HomeGetWindow | Unset): Look-back window for new issues, loss, work and traffic
            (default 24h). Failing jobs are judged over 7 days

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | Home
    """

    return (
        await asyncio_detailed(
            client=client,
            environment=environment,
            app_id=app_id,
            window=window,
        )
    ).parsed
