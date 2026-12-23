from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.handoffs_output_body import HandoffsOutputBody
from ...models.insights_handoffs_category import InsightsHandoffsCategory
from ...models.insights_handoffs_interval import InsightsHandoffsInterval
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    interval: InsightsHandoffsInterval | Unset = UNSET,
    category: InsightsHandoffsCategory | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    app_id: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
    environment_id: list[str] | None | Unset = UNSET,
    agent: str | Unset = UNSET,
    user: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["since"] = since

    params["until"] = until

    json_interval: str | Unset = UNSET
    if not isinstance(interval, Unset):
        json_interval = interval.value

    params["interval"] = json_interval

    json_category: str | Unset = UNSET
    if not isinstance(category, Unset):
        json_category = category.value

    params["category"] = json_category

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

    params["agent"] = agent

    params["user"] = user

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/insights/handoffs",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | HandoffsOutputBody:
    if response.is_success:
        response_200 = HandoffsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | HandoffsOutputBody]:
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
    interval: InsightsHandoffsInterval | Unset = UNSET,
    category: InsightsHandoffsCategory | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    app_id: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
    environment_id: list[str] | None | Unset = UNSET,
    agent: str | Unset = UNSET,
    user: str | Unset = UNSET,
) -> Response[ErrorModel | HandoffsOutputBody]:
    """Who hands work to whom between agents, with volumes

    Args:
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now
        interval (InsightsHandoffsInterval | Unset): Bucket size for series (default auto: at most
            120 buckets)
        category (InsightsHandoffsCategory | Unset): agent (default): agent traces, where an agent
            or model did work; all: every trace
        app (list[str] | None | Unset): Keep spans from any of these application ids
        app_id (list[str] | None | Unset): Same as app
        environment (list[str] | None | Unset): Keep spans from any of these environments (slug or
            id)
        environment_id (list[str] | None | Unset): Same as environment
        agent (str | Unset): Keep runs with a span from this agent
        user (str | Unset): Keep runs with a span about this end user

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | HandoffsOutputBody]
    """

    kwargs = _get_kwargs(
        since=since,
        until=until,
        interval=interval,
        category=category,
        app=app,
        app_id=app_id,
        environment=environment,
        environment_id=environment_id,
        agent=agent,
        user=user,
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
    interval: InsightsHandoffsInterval | Unset = UNSET,
    category: InsightsHandoffsCategory | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    app_id: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
    environment_id: list[str] | None | Unset = UNSET,
    agent: str | Unset = UNSET,
    user: str | Unset = UNSET,
) -> ErrorModel | HandoffsOutputBody | None:
    """Who hands work to whom between agents, with volumes

    Args:
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now
        interval (InsightsHandoffsInterval | Unset): Bucket size for series (default auto: at most
            120 buckets)
        category (InsightsHandoffsCategory | Unset): agent (default): agent traces, where an agent
            or model did work; all: every trace
        app (list[str] | None | Unset): Keep spans from any of these application ids
        app_id (list[str] | None | Unset): Same as app
        environment (list[str] | None | Unset): Keep spans from any of these environments (slug or
            id)
        environment_id (list[str] | None | Unset): Same as environment
        agent (str | Unset): Keep runs with a span from this agent
        user (str | Unset): Keep runs with a span about this end user

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | HandoffsOutputBody
    """

    return sync_detailed(
        client=client,
        since=since,
        until=until,
        interval=interval,
        category=category,
        app=app,
        app_id=app_id,
        environment=environment,
        environment_id=environment_id,
        agent=agent,
        user=user,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    interval: InsightsHandoffsInterval | Unset = UNSET,
    category: InsightsHandoffsCategory | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    app_id: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
    environment_id: list[str] | None | Unset = UNSET,
    agent: str | Unset = UNSET,
    user: str | Unset = UNSET,
) -> Response[ErrorModel | HandoffsOutputBody]:
    """Who hands work to whom between agents, with volumes

    Args:
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now
        interval (InsightsHandoffsInterval | Unset): Bucket size for series (default auto: at most
            120 buckets)
        category (InsightsHandoffsCategory | Unset): agent (default): agent traces, where an agent
            or model did work; all: every trace
        app (list[str] | None | Unset): Keep spans from any of these application ids
        app_id (list[str] | None | Unset): Same as app
        environment (list[str] | None | Unset): Keep spans from any of these environments (slug or
            id)
        environment_id (list[str] | None | Unset): Same as environment
        agent (str | Unset): Keep runs with a span from this agent
        user (str | Unset): Keep runs with a span about this end user

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | HandoffsOutputBody]
    """

    kwargs = _get_kwargs(
        since=since,
        until=until,
        interval=interval,
        category=category,
        app=app,
        app_id=app_id,
        environment=environment,
        environment_id=environment_id,
        agent=agent,
        user=user,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    interval: InsightsHandoffsInterval | Unset = UNSET,
    category: InsightsHandoffsCategory | Unset = UNSET,
    app: list[str] | None | Unset = UNSET,
    app_id: list[str] | None | Unset = UNSET,
    environment: list[str] | None | Unset = UNSET,
    environment_id: list[str] | None | Unset = UNSET,
    agent: str | Unset = UNSET,
    user: str | Unset = UNSET,
) -> ErrorModel | HandoffsOutputBody | None:
    """Who hands work to whom between agents, with volumes

    Args:
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now
        interval (InsightsHandoffsInterval | Unset): Bucket size for series (default auto: at most
            120 buckets)
        category (InsightsHandoffsCategory | Unset): agent (default): agent traces, where an agent
            or model did work; all: every trace
        app (list[str] | None | Unset): Keep spans from any of these application ids
        app_id (list[str] | None | Unset): Same as app
        environment (list[str] | None | Unset): Keep spans from any of these environments (slug or
            id)
        environment_id (list[str] | None | Unset): Same as environment
        agent (str | Unset): Keep runs with a span from this agent
        user (str | Unset): Keep runs with a span about this end user

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | HandoffsOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            since=since,
            until=until,
            interval=interval,
            category=category,
            app=app,
            app_id=app_id,
            environment=environment,
            environment_id=environment_id,
            agent=agent,
            user=user,
        )
    ).parsed
