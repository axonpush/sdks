from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.metric_rollup_dto import MetricRollupDTO
from ...models.metrics_rollup_interval import MetricsRollupInterval
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    name: str,
    interval: MetricsRollupInterval | Unset = UNSET,
    group_by: str | Unset = UNSET,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["name"] = name

    json_interval: str | Unset = UNSET
    if not isinstance(interval, Unset):
        json_interval = interval.value

    params["interval"] = json_interval

    params["groupBy"] = group_by

    params["appId"] = app_id

    params["environmentId"] = environment_id

    params["since"] = since

    params["until"] = until

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/metrics/rollup",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | MetricRollupDTO:
    if response.is_success:
        response_200 = MetricRollupDTO.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | MetricRollupDTO]:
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
    name: str,
    interval: MetricsRollupInterval | Unset = UNSET,
    group_by: str | Unset = UNSET,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
) -> Response[ErrorModel | MetricRollupDTO]:
    """Roll one metric up over time with cumulative series turned into deltas and quantiles estimated from
    histogram buckets

    Args:
        name (str):
        interval (MetricsRollupInterval | Unset): Bucket size (default 1h)
        group_by (str | Unset): Attribute key to split by; top 10 groups
        app_id (str | Unset):
        environment_id (str | Unset): Environment slug or id
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | MetricRollupDTO]
    """

    kwargs = _get_kwargs(
        name=name,
        interval=interval,
        group_by=group_by,
        app_id=app_id,
        environment_id=environment_id,
        since=since,
        until=until,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    name: str,
    interval: MetricsRollupInterval | Unset = UNSET,
    group_by: str | Unset = UNSET,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
) -> ErrorModel | MetricRollupDTO | None:
    """Roll one metric up over time with cumulative series turned into deltas and quantiles estimated from
    histogram buckets

    Args:
        name (str):
        interval (MetricsRollupInterval | Unset): Bucket size (default 1h)
        group_by (str | Unset): Attribute key to split by; top 10 groups
        app_id (str | Unset):
        environment_id (str | Unset): Environment slug or id
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | MetricRollupDTO
    """

    return sync_detailed(
        client=client,
        name=name,
        interval=interval,
        group_by=group_by,
        app_id=app_id,
        environment_id=environment_id,
        since=since,
        until=until,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    name: str,
    interval: MetricsRollupInterval | Unset = UNSET,
    group_by: str | Unset = UNSET,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
) -> Response[ErrorModel | MetricRollupDTO]:
    """Roll one metric up over time with cumulative series turned into deltas and quantiles estimated from
    histogram buckets

    Args:
        name (str):
        interval (MetricsRollupInterval | Unset): Bucket size (default 1h)
        group_by (str | Unset): Attribute key to split by; top 10 groups
        app_id (str | Unset):
        environment_id (str | Unset): Environment slug or id
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | MetricRollupDTO]
    """

    kwargs = _get_kwargs(
        name=name,
        interval=interval,
        group_by=group_by,
        app_id=app_id,
        environment_id=environment_id,
        since=since,
        until=until,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    name: str,
    interval: MetricsRollupInterval | Unset = UNSET,
    group_by: str | Unset = UNSET,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
) -> ErrorModel | MetricRollupDTO | None:
    """Roll one metric up over time with cumulative series turned into deltas and quantiles estimated from
    histogram buckets

    Args:
        name (str):
        interval (MetricsRollupInterval | Unset): Bucket size (default 1h)
        group_by (str | Unset): Attribute key to split by; top 10 groups
        app_id (str | Unset):
        environment_id (str | Unset): Environment slug or id
        since (str | Unset): Window start (RFC3339); defaults to 24h before until
        until (str | Unset): Window end (RFC3339); defaults to now

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | MetricRollupDTO
    """

    return (
        await asyncio_detailed(
            client=client,
            name=name,
            interval=interval,
            group_by=group_by,
            app_id=app_id,
            environment_id=environment_id,
            since=since,
            until=until,
        )
    ).parsed
