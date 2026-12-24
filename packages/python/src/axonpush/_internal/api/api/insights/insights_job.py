from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.job_output_body import JobOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    service: str | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    app_id: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
    environment_id: list[str] | None | Unset = UNSET,
    name: str,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["since"] = since

    params["until"] = until

    params["service"] = service

    json_app: list[str] | None | Unset
    if isinstance(app, Unset):
        json_app = UNSET
    elif isinstance(app, list):
        json_app = app

    else:
        json_app = app
    params["app"] = json_app

    json_app_id: list[str] | None | Unset
    if isinstance(app_id, Unset):
        json_app_id = UNSET
    elif isinstance(app_id, list):
        json_app_id = app_id

    else:
        json_app_id = app_id
    params["appId"] = json_app_id

    json_environment: list[str] | None | Unset
    if isinstance(environment, Unset):
        json_environment = UNSET
    elif isinstance(environment, list):
        json_environment = environment

    else:
        json_environment = environment
    params["environment"] = json_environment

    json_environment_id: list[str] | None | Unset
    if isinstance(environment_id, Unset):
        json_environment_id = UNSET
    elif isinstance(environment_id, list):
        json_environment_id = environment_id

    else:
        json_environment_id = environment_id
    params["environmentId"] = json_environment_id

    params["name"] = name

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/insights/job",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | JobOutputBody:
    if response.is_success:
        response_200 = JobOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | JobOutputBody]:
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
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    service: str | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    app_id: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
    environment_id: list[str] | None | Unset = UNSET,
    name: str,
    limit: int | Unset = UNSET,
) -> Response[ErrorModel | JobOutputBody]:
    """One job's recent runs with their attempts, and its results counted by reason

    Args:
        since (str | Unset): Window start (RFC3339); defaults to 7 days before until
        until (str | Unset): Window end (RFC3339); defaults to now
        service (str | Unset): Keep jobs of this service
        app (list[str] | None | Unset): Keep jobs from any of these application ids
        app_id (list[str] | None | Unset): Same as app
        environment (list[str] | None | Unset): Keep jobs from any of these environments (slug or
            id)
        environment_id (list[str] | None | Unset): Same as environment
        name (str): Job name (axonpush.job.name)
        limit (int | Unset): Most runs to return (default 50)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | JobOutputBody]
    """

    kwargs = _get_kwargs(
        since=since,
        until=until,
        service=service,
        app=app,
        app_id=app_id,
        environment=environment,
        environment_id=environment_id,
        name=name,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    service: str | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    app_id: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
    environment_id: list[str] | None | Unset = UNSET,
    name: str,
    limit: int | Unset = UNSET,
) -> ErrorModel | JobOutputBody | None:
    """One job's recent runs with their attempts, and its results counted by reason

    Args:
        since (str | Unset): Window start (RFC3339); defaults to 7 days before until
        until (str | Unset): Window end (RFC3339); defaults to now
        service (str | Unset): Keep jobs of this service
        app (list[str] | None | Unset): Keep jobs from any of these application ids
        app_id (list[str] | None | Unset): Same as app
        environment (list[str] | None | Unset): Keep jobs from any of these environments (slug or
            id)
        environment_id (list[str] | None | Unset): Same as environment
        name (str): Job name (axonpush.job.name)
        limit (int | Unset): Most runs to return (default 50)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | JobOutputBody
    """

    return sync_detailed(
        client=client,
        since=since,
        until=until,
        service=service,
        app=app,
        app_id=app_id,
        environment=environment,
        environment_id=environment_id,
        name=name,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    service: str | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    app_id: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
    environment_id: list[str] | None | Unset = UNSET,
    name: str,
    limit: int | Unset = UNSET,
) -> Response[ErrorModel | JobOutputBody]:
    """One job's recent runs with their attempts, and its results counted by reason

    Args:
        since (str | Unset): Window start (RFC3339); defaults to 7 days before until
        until (str | Unset): Window end (RFC3339); defaults to now
        service (str | Unset): Keep jobs of this service
        app (list[str] | None | Unset): Keep jobs from any of these application ids
        app_id (list[str] | None | Unset): Same as app
        environment (list[str] | None | Unset): Keep jobs from any of these environments (slug or
            id)
        environment_id (list[str] | None | Unset): Same as environment
        name (str): Job name (axonpush.job.name)
        limit (int | Unset): Most runs to return (default 50)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | JobOutputBody]
    """

    kwargs = _get_kwargs(
        since=since,
        until=until,
        service=service,
        app=app,
        app_id=app_id,
        environment=environment,
        environment_id=environment_id,
        name=name,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    service: str | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    app_id: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
    environment_id: list[str] | None | Unset = UNSET,
    name: str,
    limit: int | Unset = UNSET,
) -> ErrorModel | JobOutputBody | None:
    """One job's recent runs with their attempts, and its results counted by reason

    Args:
        since (str | Unset): Window start (RFC3339); defaults to 7 days before until
        until (str | Unset): Window end (RFC3339); defaults to now
        service (str | Unset): Keep jobs of this service
        app (list[str] | None | Unset): Keep jobs from any of these application ids
        app_id (list[str] | None | Unset): Same as app
        environment (list[str] | None | Unset): Keep jobs from any of these environments (slug or
            id)
        environment_id (list[str] | None | Unset): Same as environment
        name (str): Job name (axonpush.job.name)
        limit (int | Unset): Most runs to return (default 50)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | JobOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            since=since,
            until=until,
            service=service,
            app=app,
            app_id=app_id,
            environment=environment,
            environment_id=environment_id,
            name=name,
            limit=limit,
        )
    ).parsed
