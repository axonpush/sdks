from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.dashboard import Dashboard
from ...models.error_model import ErrorModel
from ...models.update_dashboard_input_body import UpdateDashboardInputBody
from ...types import UNSET, Response


def _get_kwargs(
    dashboard_id: str,
    *,
    body: UpdateDashboardInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/dashboards/{dashboard_id}".format(
            dashboard_id=quote(str(dashboard_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Dashboard | ErrorModel:
    if response.is_success:
        response_200 = Dashboard.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[Dashboard | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    dashboard_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDashboardInputBody,
) -> Response[Dashboard | ErrorModel]:
    r"""Change a dashboard's title, description, spec or pinning

     Only the fields you send change; spec replaces the whole spec. Send expectedUpdatedAt from your last
    read so a concurrent edit is not overwritten (409 if it was).

    Workflow for an agent building a dashboard:
    1. events_fields lists the fields and sample values in this organisation's telemetry (logs, spans,
    events).
    2. Draft one SQL query per panel and run it with events_query (since/until required) to check it
    returns what you expect.
    3. dashboards_validate the spec, fix every error, then dashboards_create (or dashboards_get then
    dashboards_update).

    Spec (version 1):
    - timeRange: default range shared by all panels: 15m, 1h, 6h, 24h (default), 7d, 14d or 30d. Viewers
    can change it; every panel reruns over the chosen range.
    - variables: up to two dashboard-wide filters, {\"name\": \"environment\"} and {\"name\":
    \"service\"}, each with an optional \"default\". They are applied to every panel by the server
    (environment scope and service.name), so do not filter on them in the SQL.
    - panels: up to 48, each {id, title, description?, type, query, layout {x, y, w, h}, unit?,
    stacked?, thresholds?}.
      - layout is a 12-column grid: x 0-11, w 1-12 with x + w <= 12, y from 0, h 1-12 rows of about
    80px. Panels must not overlap. Typical sizes: stat w 3 h 2, chart w 6 h 4, table w 12 h 5.
      - type and the result shape it needs:
        - line, area, bar: a time series. First column date_bin($__interval, _time), an optional text
    series column, then one or more numeric columns. stacked stacks area and bar series.
        - stat: one number, taken from the last column of the first row.
        - table: any rows.
        - toplist: a label column then a numeric column, ordered and limited (ORDER BY 2 DESC LIMIT 10).
        - heatmap: three columns: date_bin($__interval, _time), a numeric bucket, a count.
      - query: the events_query SQL subset (FROM logs, spans or events). Write date_bin($__interval,
    _time) rather than a fixed width: $__interval expands to a width that keeps the range under 200
    buckets (for example 5 minutes at 6h, 10 minutes at 24h, 6 hours at 30d). The time window and scope
    are applied by the server; do not filter on _time.
      - unit: none, count, percent, ms, s, bytes, usd or tokens.
      - thresholds: up to four {value, color} with color ok, warning or critical. A stat turns the
    colour of the highest threshold it reaches; charts draw a line at each value.

    Example:
    {\"title\": \"Agent health\", \"spec\": {\"version\": 1, \"timeRange\": \"24h\", \"variables\":
    [{\"name\": \"environment\"}, {\"name\": \"service\"}], \"panels\": [
     {\"id\": \"runs\", \"title\": \"Agent runs\", \"type\": \"stat\", \"unit\": \"count\", \"layout\":
    {\"x\": 0, \"y\": 0, \"w\": 3, \"h\": 2}, \"query\": \"SELECT count(*) FROM spans WHERE
    attributes.\\"gen_ai.operation.name\\" = 'invoke_agent'\"},
     {\"id\": \"errors\", \"title\": \"Errors by service\", \"type\": \"bar\", \"stacked\": true,
    \"layout\": {\"x\": 3, \"y\": 0, \"w\": 9, \"h\": 4}, \"query\": \"SELECT date_bin($__interval,
    _time), service, count(*) FROM events WHERE level = 'error' OR status = 'error' GROUP BY 1, 2 ORDER
    BY 1\"},
     {\"id\": \"p95\", \"title\": \"p95 latency by operation\", \"type\": \"toplist\", \"unit\": \"ms\",
    \"thresholds\": [{\"value\": 2000, \"color\": \"warning\"}], \"layout\": {\"x\": 0, \"y\": 4, \"w\":
    12, \"h\": 4}, \"query\": \"SELECT operation, percentile_cont(0.95) WITHIN GROUP (ORDER BY
    duration_ms) AS p95 FROM spans GROUP BY 1 ORDER BY p95 DESC LIMIT 10\"}]}}

    Args:
        dashboard_id (str):
        body (UpdateDashboardInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Dashboard | ErrorModel]
    """

    kwargs = _get_kwargs(
        dashboard_id=dashboard_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    dashboard_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDashboardInputBody,
) -> Dashboard | ErrorModel | None:
    r"""Change a dashboard's title, description, spec or pinning

     Only the fields you send change; spec replaces the whole spec. Send expectedUpdatedAt from your last
    read so a concurrent edit is not overwritten (409 if it was).

    Workflow for an agent building a dashboard:
    1. events_fields lists the fields and sample values in this organisation's telemetry (logs, spans,
    events).
    2. Draft one SQL query per panel and run it with events_query (since/until required) to check it
    returns what you expect.
    3. dashboards_validate the spec, fix every error, then dashboards_create (or dashboards_get then
    dashboards_update).

    Spec (version 1):
    - timeRange: default range shared by all panels: 15m, 1h, 6h, 24h (default), 7d, 14d or 30d. Viewers
    can change it; every panel reruns over the chosen range.
    - variables: up to two dashboard-wide filters, {\"name\": \"environment\"} and {\"name\":
    \"service\"}, each with an optional \"default\". They are applied to every panel by the server
    (environment scope and service.name), so do not filter on them in the SQL.
    - panels: up to 48, each {id, title, description?, type, query, layout {x, y, w, h}, unit?,
    stacked?, thresholds?}.
      - layout is a 12-column grid: x 0-11, w 1-12 with x + w <= 12, y from 0, h 1-12 rows of about
    80px. Panels must not overlap. Typical sizes: stat w 3 h 2, chart w 6 h 4, table w 12 h 5.
      - type and the result shape it needs:
        - line, area, bar: a time series. First column date_bin($__interval, _time), an optional text
    series column, then one or more numeric columns. stacked stacks area and bar series.
        - stat: one number, taken from the last column of the first row.
        - table: any rows.
        - toplist: a label column then a numeric column, ordered and limited (ORDER BY 2 DESC LIMIT 10).
        - heatmap: three columns: date_bin($__interval, _time), a numeric bucket, a count.
      - query: the events_query SQL subset (FROM logs, spans or events). Write date_bin($__interval,
    _time) rather than a fixed width: $__interval expands to a width that keeps the range under 200
    buckets (for example 5 minutes at 6h, 10 minutes at 24h, 6 hours at 30d). The time window and scope
    are applied by the server; do not filter on _time.
      - unit: none, count, percent, ms, s, bytes, usd or tokens.
      - thresholds: up to four {value, color} with color ok, warning or critical. A stat turns the
    colour of the highest threshold it reaches; charts draw a line at each value.

    Example:
    {\"title\": \"Agent health\", \"spec\": {\"version\": 1, \"timeRange\": \"24h\", \"variables\":
    [{\"name\": \"environment\"}, {\"name\": \"service\"}], \"panels\": [
     {\"id\": \"runs\", \"title\": \"Agent runs\", \"type\": \"stat\", \"unit\": \"count\", \"layout\":
    {\"x\": 0, \"y\": 0, \"w\": 3, \"h\": 2}, \"query\": \"SELECT count(*) FROM spans WHERE
    attributes.\\"gen_ai.operation.name\\" = 'invoke_agent'\"},
     {\"id\": \"errors\", \"title\": \"Errors by service\", \"type\": \"bar\", \"stacked\": true,
    \"layout\": {\"x\": 3, \"y\": 0, \"w\": 9, \"h\": 4}, \"query\": \"SELECT date_bin($__interval,
    _time), service, count(*) FROM events WHERE level = 'error' OR status = 'error' GROUP BY 1, 2 ORDER
    BY 1\"},
     {\"id\": \"p95\", \"title\": \"p95 latency by operation\", \"type\": \"toplist\", \"unit\": \"ms\",
    \"thresholds\": [{\"value\": 2000, \"color\": \"warning\"}], \"layout\": {\"x\": 0, \"y\": 4, \"w\":
    12, \"h\": 4}, \"query\": \"SELECT operation, percentile_cont(0.95) WITHIN GROUP (ORDER BY
    duration_ms) AS p95 FROM spans GROUP BY 1 ORDER BY p95 DESC LIMIT 10\"}]}}

    Args:
        dashboard_id (str):
        body (UpdateDashboardInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Dashboard | ErrorModel
    """

    return sync_detailed(
        dashboard_id=dashboard_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    dashboard_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDashboardInputBody,
) -> Response[Dashboard | ErrorModel]:
    r"""Change a dashboard's title, description, spec or pinning

     Only the fields you send change; spec replaces the whole spec. Send expectedUpdatedAt from your last
    read so a concurrent edit is not overwritten (409 if it was).

    Workflow for an agent building a dashboard:
    1. events_fields lists the fields and sample values in this organisation's telemetry (logs, spans,
    events).
    2. Draft one SQL query per panel and run it with events_query (since/until required) to check it
    returns what you expect.
    3. dashboards_validate the spec, fix every error, then dashboards_create (or dashboards_get then
    dashboards_update).

    Spec (version 1):
    - timeRange: default range shared by all panels: 15m, 1h, 6h, 24h (default), 7d, 14d or 30d. Viewers
    can change it; every panel reruns over the chosen range.
    - variables: up to two dashboard-wide filters, {\"name\": \"environment\"} and {\"name\":
    \"service\"}, each with an optional \"default\". They are applied to every panel by the server
    (environment scope and service.name), so do not filter on them in the SQL.
    - panels: up to 48, each {id, title, description?, type, query, layout {x, y, w, h}, unit?,
    stacked?, thresholds?}.
      - layout is a 12-column grid: x 0-11, w 1-12 with x + w <= 12, y from 0, h 1-12 rows of about
    80px. Panels must not overlap. Typical sizes: stat w 3 h 2, chart w 6 h 4, table w 12 h 5.
      - type and the result shape it needs:
        - line, area, bar: a time series. First column date_bin($__interval, _time), an optional text
    series column, then one or more numeric columns. stacked stacks area and bar series.
        - stat: one number, taken from the last column of the first row.
        - table: any rows.
        - toplist: a label column then a numeric column, ordered and limited (ORDER BY 2 DESC LIMIT 10).
        - heatmap: three columns: date_bin($__interval, _time), a numeric bucket, a count.
      - query: the events_query SQL subset (FROM logs, spans or events). Write date_bin($__interval,
    _time) rather than a fixed width: $__interval expands to a width that keeps the range under 200
    buckets (for example 5 minutes at 6h, 10 minutes at 24h, 6 hours at 30d). The time window and scope
    are applied by the server; do not filter on _time.
      - unit: none, count, percent, ms, s, bytes, usd or tokens.
      - thresholds: up to four {value, color} with color ok, warning or critical. A stat turns the
    colour of the highest threshold it reaches; charts draw a line at each value.

    Example:
    {\"title\": \"Agent health\", \"spec\": {\"version\": 1, \"timeRange\": \"24h\", \"variables\":
    [{\"name\": \"environment\"}, {\"name\": \"service\"}], \"panels\": [
     {\"id\": \"runs\", \"title\": \"Agent runs\", \"type\": \"stat\", \"unit\": \"count\", \"layout\":
    {\"x\": 0, \"y\": 0, \"w\": 3, \"h\": 2}, \"query\": \"SELECT count(*) FROM spans WHERE
    attributes.\\"gen_ai.operation.name\\" = 'invoke_agent'\"},
     {\"id\": \"errors\", \"title\": \"Errors by service\", \"type\": \"bar\", \"stacked\": true,
    \"layout\": {\"x\": 3, \"y\": 0, \"w\": 9, \"h\": 4}, \"query\": \"SELECT date_bin($__interval,
    _time), service, count(*) FROM events WHERE level = 'error' OR status = 'error' GROUP BY 1, 2 ORDER
    BY 1\"},
     {\"id\": \"p95\", \"title\": \"p95 latency by operation\", \"type\": \"toplist\", \"unit\": \"ms\",
    \"thresholds\": [{\"value\": 2000, \"color\": \"warning\"}], \"layout\": {\"x\": 0, \"y\": 4, \"w\":
    12, \"h\": 4}, \"query\": \"SELECT operation, percentile_cont(0.95) WITHIN GROUP (ORDER BY
    duration_ms) AS p95 FROM spans GROUP BY 1 ORDER BY p95 DESC LIMIT 10\"}]}}

    Args:
        dashboard_id (str):
        body (UpdateDashboardInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Dashboard | ErrorModel]
    """

    kwargs = _get_kwargs(
        dashboard_id=dashboard_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    dashboard_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: UpdateDashboardInputBody,
) -> Dashboard | ErrorModel | None:
    r"""Change a dashboard's title, description, spec or pinning

     Only the fields you send change; spec replaces the whole spec. Send expectedUpdatedAt from your last
    read so a concurrent edit is not overwritten (409 if it was).

    Workflow for an agent building a dashboard:
    1. events_fields lists the fields and sample values in this organisation's telemetry (logs, spans,
    events).
    2. Draft one SQL query per panel and run it with events_query (since/until required) to check it
    returns what you expect.
    3. dashboards_validate the spec, fix every error, then dashboards_create (or dashboards_get then
    dashboards_update).

    Spec (version 1):
    - timeRange: default range shared by all panels: 15m, 1h, 6h, 24h (default), 7d, 14d or 30d. Viewers
    can change it; every panel reruns over the chosen range.
    - variables: up to two dashboard-wide filters, {\"name\": \"environment\"} and {\"name\":
    \"service\"}, each with an optional \"default\". They are applied to every panel by the server
    (environment scope and service.name), so do not filter on them in the SQL.
    - panels: up to 48, each {id, title, description?, type, query, layout {x, y, w, h}, unit?,
    stacked?, thresholds?}.
      - layout is a 12-column grid: x 0-11, w 1-12 with x + w <= 12, y from 0, h 1-12 rows of about
    80px. Panels must not overlap. Typical sizes: stat w 3 h 2, chart w 6 h 4, table w 12 h 5.
      - type and the result shape it needs:
        - line, area, bar: a time series. First column date_bin($__interval, _time), an optional text
    series column, then one or more numeric columns. stacked stacks area and bar series.
        - stat: one number, taken from the last column of the first row.
        - table: any rows.
        - toplist: a label column then a numeric column, ordered and limited (ORDER BY 2 DESC LIMIT 10).
        - heatmap: three columns: date_bin($__interval, _time), a numeric bucket, a count.
      - query: the events_query SQL subset (FROM logs, spans or events). Write date_bin($__interval,
    _time) rather than a fixed width: $__interval expands to a width that keeps the range under 200
    buckets (for example 5 minutes at 6h, 10 minutes at 24h, 6 hours at 30d). The time window and scope
    are applied by the server; do not filter on _time.
      - unit: none, count, percent, ms, s, bytes, usd or tokens.
      - thresholds: up to four {value, color} with color ok, warning or critical. A stat turns the
    colour of the highest threshold it reaches; charts draw a line at each value.

    Example:
    {\"title\": \"Agent health\", \"spec\": {\"version\": 1, \"timeRange\": \"24h\", \"variables\":
    [{\"name\": \"environment\"}, {\"name\": \"service\"}], \"panels\": [
     {\"id\": \"runs\", \"title\": \"Agent runs\", \"type\": \"stat\", \"unit\": \"count\", \"layout\":
    {\"x\": 0, \"y\": 0, \"w\": 3, \"h\": 2}, \"query\": \"SELECT count(*) FROM spans WHERE
    attributes.\\"gen_ai.operation.name\\" = 'invoke_agent'\"},
     {\"id\": \"errors\", \"title\": \"Errors by service\", \"type\": \"bar\", \"stacked\": true,
    \"layout\": {\"x\": 3, \"y\": 0, \"w\": 9, \"h\": 4}, \"query\": \"SELECT date_bin($__interval,
    _time), service, count(*) FROM events WHERE level = 'error' OR status = 'error' GROUP BY 1, 2 ORDER
    BY 1\"},
     {\"id\": \"p95\", \"title\": \"p95 latency by operation\", \"type\": \"toplist\", \"unit\": \"ms\",
    \"thresholds\": [{\"value\": 2000, \"color\": \"warning\"}], \"layout\": {\"x\": 0, \"y\": 4, \"w\":
    12, \"h\": 4}, \"query\": \"SELECT operation, percentile_cont(0.95) WITHIN GROUP (ORDER BY
    duration_ms) AS p95 FROM spans GROUP BY 1 ORDER BY p95 DESC LIMIT 10\"}]}}

    Args:
        dashboard_id (str):
        body (UpdateDashboardInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Dashboard | ErrorModel
    """

    return (
        await asyncio_detailed(
            dashboard_id=dashboard_id,
            client=client,
            body=body,
        )
    ).parsed
