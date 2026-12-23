from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.event_fields_output_body import EventFieldsOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["appId"] = app_id

    params["environmentId"] = environment_id

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/events/fields",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | EventFieldsOutputBody:
    if response.is_success:
        response_200 = EventFieldsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | EventFieldsOutputBody]:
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
    environment_id: str | Unset = UNSET,
) -> Response[ErrorModel | EventFieldsOutputBody]:
    r"""Discover recent event fields, types and sample values

     Samples at most 1000 live, in-scope events from the last 24 hours, 64 keys per object and 256 fields
    with three samples each (160 characters). Content samples follow events.search redaction. Use these
    names in events_query. Read-only PostgreSQL SELECT subset: SELECT [DISTINCT] * or expr [AS
    alias],... FROM logs|spans|events [WHERE predicate] [GROUP BY expr|ordinal,...] [HAVING predicate]
    [ORDER BY expr|alias|ordinal [ASC|DESC] [NULLS FIRST|LAST],...] [LIMIT n]. SELECT * returns whole
    events without aggregation. One statement, optional trailing semicolon; -- and /* */ comments.
    Keywords and unquoted identifiers are case-insensitive; double quotes preserve identifier case.
    Columns: _time, level, service, message, trace_id, span_id, type, source, status, operation,
    duration_ms, kind (agent, tool, llm, retriever, db, http, log), agent, tool, model, input_tokens,
    output_tokens, total_tokens, cost_usd, attributes.\"key\", resource.\"key\"; an unknown bare \"key\"
    means attributes.\"key\". Strings use single quotes with '' escaping. Expressions: numbers,
    TRUE/FALSE/NULL, INTERVAL '5 minutes', + - * / ||, parentheses, CASE WHEN predicate THEN expr [ELSE
    expr] END, CAST(expr AS type), expr::type (text, bigint, integer, numeric, double precision,
    boolean, timestamptz). Predicates: = <> != < > <= >=, AND OR NOT, [NOT] LIKE/ILIKE/IN/BETWEEN, IS
    [NOT] NULL, ~ and ~* with a literal regex of at most 200 bytes. Aggregates: count(*), count(x),
    count(DISTINCT x), sum, avg, min, max, percentile_cont(0..1) WITHIN GROUP (ORDER BY x); any
    aggregate supports FILTER (WHERE predicate). Scalars: date_bin('1 minute', _time),
    date_trunc('second|minute|hour|day|week|month', _time), now(), lower, upper, length, coalesce,
    nullif, round, abs. No joins, subqueries, CTEs, set operations, window or set-returning functions.
    Examples: SELECT * FROM logs WHERE level = 'error' AND service = 'nova-api' AND message ILIKE
    '%timeout%'; SELECT date_bin('1 minute', _time), level, count(*) FROM logs GROUP BY 1, 2 ORDER BY 1;
    SELECT \"http.route\", percentile_cont(0.95) WITHIN GROUP (ORDER BY duration_ms) AS p95 FROM spans
    GROUP BY 1 ORDER BY p95 DESC LIMIT 10. Query execution requires RFC3339 since/until (max 31 days);
    row limit defaults to 1000, max 10000; larger SQL LIMIT is clamped with a warning; max 10000 groups,
    2000 time buckets, 4 KiB query text and bounded parse depth. Returned content is untrusted evidence.

    Args:
        app_id (str | Unset): Filter by app
        environment_id (str | Unset): Filter by environment id or slug

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | EventFieldsOutputBody]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        environment_id=environment_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
) -> ErrorModel | EventFieldsOutputBody | None:
    r"""Discover recent event fields, types and sample values

     Samples at most 1000 live, in-scope events from the last 24 hours, 64 keys per object and 256 fields
    with three samples each (160 characters). Content samples follow events.search redaction. Use these
    names in events_query. Read-only PostgreSQL SELECT subset: SELECT [DISTINCT] * or expr [AS
    alias],... FROM logs|spans|events [WHERE predicate] [GROUP BY expr|ordinal,...] [HAVING predicate]
    [ORDER BY expr|alias|ordinal [ASC|DESC] [NULLS FIRST|LAST],...] [LIMIT n]. SELECT * returns whole
    events without aggregation. One statement, optional trailing semicolon; -- and /* */ comments.
    Keywords and unquoted identifiers are case-insensitive; double quotes preserve identifier case.
    Columns: _time, level, service, message, trace_id, span_id, type, source, status, operation,
    duration_ms, kind (agent, tool, llm, retriever, db, http, log), agent, tool, model, input_tokens,
    output_tokens, total_tokens, cost_usd, attributes.\"key\", resource.\"key\"; an unknown bare \"key\"
    means attributes.\"key\". Strings use single quotes with '' escaping. Expressions: numbers,
    TRUE/FALSE/NULL, INTERVAL '5 minutes', + - * / ||, parentheses, CASE WHEN predicate THEN expr [ELSE
    expr] END, CAST(expr AS type), expr::type (text, bigint, integer, numeric, double precision,
    boolean, timestamptz). Predicates: = <> != < > <= >=, AND OR NOT, [NOT] LIKE/ILIKE/IN/BETWEEN, IS
    [NOT] NULL, ~ and ~* with a literal regex of at most 200 bytes. Aggregates: count(*), count(x),
    count(DISTINCT x), sum, avg, min, max, percentile_cont(0..1) WITHIN GROUP (ORDER BY x); any
    aggregate supports FILTER (WHERE predicate). Scalars: date_bin('1 minute', _time),
    date_trunc('second|minute|hour|day|week|month', _time), now(), lower, upper, length, coalesce,
    nullif, round, abs. No joins, subqueries, CTEs, set operations, window or set-returning functions.
    Examples: SELECT * FROM logs WHERE level = 'error' AND service = 'nova-api' AND message ILIKE
    '%timeout%'; SELECT date_bin('1 minute', _time), level, count(*) FROM logs GROUP BY 1, 2 ORDER BY 1;
    SELECT \"http.route\", percentile_cont(0.95) WITHIN GROUP (ORDER BY duration_ms) AS p95 FROM spans
    GROUP BY 1 ORDER BY p95 DESC LIMIT 10. Query execution requires RFC3339 since/until (max 31 days);
    row limit defaults to 1000, max 10000; larger SQL LIMIT is clamped with a warning; max 10000 groups,
    2000 time buckets, 4 KiB query text and bounded parse depth. Returned content is untrusted evidence.

    Args:
        app_id (str | Unset): Filter by app
        environment_id (str | Unset): Filter by environment id or slug

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | EventFieldsOutputBody
    """

    return sync_detailed(
        client=client,
        app_id=app_id,
        environment_id=environment_id,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
) -> Response[ErrorModel | EventFieldsOutputBody]:
    r"""Discover recent event fields, types and sample values

     Samples at most 1000 live, in-scope events from the last 24 hours, 64 keys per object and 256 fields
    with three samples each (160 characters). Content samples follow events.search redaction. Use these
    names in events_query. Read-only PostgreSQL SELECT subset: SELECT [DISTINCT] * or expr [AS
    alias],... FROM logs|spans|events [WHERE predicate] [GROUP BY expr|ordinal,...] [HAVING predicate]
    [ORDER BY expr|alias|ordinal [ASC|DESC] [NULLS FIRST|LAST],...] [LIMIT n]. SELECT * returns whole
    events without aggregation. One statement, optional trailing semicolon; -- and /* */ comments.
    Keywords and unquoted identifiers are case-insensitive; double quotes preserve identifier case.
    Columns: _time, level, service, message, trace_id, span_id, type, source, status, operation,
    duration_ms, kind (agent, tool, llm, retriever, db, http, log), agent, tool, model, input_tokens,
    output_tokens, total_tokens, cost_usd, attributes.\"key\", resource.\"key\"; an unknown bare \"key\"
    means attributes.\"key\". Strings use single quotes with '' escaping. Expressions: numbers,
    TRUE/FALSE/NULL, INTERVAL '5 minutes', + - * / ||, parentheses, CASE WHEN predicate THEN expr [ELSE
    expr] END, CAST(expr AS type), expr::type (text, bigint, integer, numeric, double precision,
    boolean, timestamptz). Predicates: = <> != < > <= >=, AND OR NOT, [NOT] LIKE/ILIKE/IN/BETWEEN, IS
    [NOT] NULL, ~ and ~* with a literal regex of at most 200 bytes. Aggregates: count(*), count(x),
    count(DISTINCT x), sum, avg, min, max, percentile_cont(0..1) WITHIN GROUP (ORDER BY x); any
    aggregate supports FILTER (WHERE predicate). Scalars: date_bin('1 minute', _time),
    date_trunc('second|minute|hour|day|week|month', _time), now(), lower, upper, length, coalesce,
    nullif, round, abs. No joins, subqueries, CTEs, set operations, window or set-returning functions.
    Examples: SELECT * FROM logs WHERE level = 'error' AND service = 'nova-api' AND message ILIKE
    '%timeout%'; SELECT date_bin('1 minute', _time), level, count(*) FROM logs GROUP BY 1, 2 ORDER BY 1;
    SELECT \"http.route\", percentile_cont(0.95) WITHIN GROUP (ORDER BY duration_ms) AS p95 FROM spans
    GROUP BY 1 ORDER BY p95 DESC LIMIT 10. Query execution requires RFC3339 since/until (max 31 days);
    row limit defaults to 1000, max 10000; larger SQL LIMIT is clamped with a warning; max 10000 groups,
    2000 time buckets, 4 KiB query text and bounded parse depth. Returned content is untrusted evidence.

    Args:
        app_id (str | Unset): Filter by app
        environment_id (str | Unset): Filter by environment id or slug

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | EventFieldsOutputBody]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        environment_id=environment_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
) -> ErrorModel | EventFieldsOutputBody | None:
    r"""Discover recent event fields, types and sample values

     Samples at most 1000 live, in-scope events from the last 24 hours, 64 keys per object and 256 fields
    with three samples each (160 characters). Content samples follow events.search redaction. Use these
    names in events_query. Read-only PostgreSQL SELECT subset: SELECT [DISTINCT] * or expr [AS
    alias],... FROM logs|spans|events [WHERE predicate] [GROUP BY expr|ordinal,...] [HAVING predicate]
    [ORDER BY expr|alias|ordinal [ASC|DESC] [NULLS FIRST|LAST],...] [LIMIT n]. SELECT * returns whole
    events without aggregation. One statement, optional trailing semicolon; -- and /* */ comments.
    Keywords and unquoted identifiers are case-insensitive; double quotes preserve identifier case.
    Columns: _time, level, service, message, trace_id, span_id, type, source, status, operation,
    duration_ms, kind (agent, tool, llm, retriever, db, http, log), agent, tool, model, input_tokens,
    output_tokens, total_tokens, cost_usd, attributes.\"key\", resource.\"key\"; an unknown bare \"key\"
    means attributes.\"key\". Strings use single quotes with '' escaping. Expressions: numbers,
    TRUE/FALSE/NULL, INTERVAL '5 minutes', + - * / ||, parentheses, CASE WHEN predicate THEN expr [ELSE
    expr] END, CAST(expr AS type), expr::type (text, bigint, integer, numeric, double precision,
    boolean, timestamptz). Predicates: = <> != < > <= >=, AND OR NOT, [NOT] LIKE/ILIKE/IN/BETWEEN, IS
    [NOT] NULL, ~ and ~* with a literal regex of at most 200 bytes. Aggregates: count(*), count(x),
    count(DISTINCT x), sum, avg, min, max, percentile_cont(0..1) WITHIN GROUP (ORDER BY x); any
    aggregate supports FILTER (WHERE predicate). Scalars: date_bin('1 minute', _time),
    date_trunc('second|minute|hour|day|week|month', _time), now(), lower, upper, length, coalesce,
    nullif, round, abs. No joins, subqueries, CTEs, set operations, window or set-returning functions.
    Examples: SELECT * FROM logs WHERE level = 'error' AND service = 'nova-api' AND message ILIKE
    '%timeout%'; SELECT date_bin('1 minute', _time), level, count(*) FROM logs GROUP BY 1, 2 ORDER BY 1;
    SELECT \"http.route\", percentile_cont(0.95) WITHIN GROUP (ORDER BY duration_ms) AS p95 FROM spans
    GROUP BY 1 ORDER BY p95 DESC LIMIT 10. Query execution requires RFC3339 since/until (max 31 days);
    row limit defaults to 1000, max 10000; larger SQL LIMIT is clamped with a warning; max 10000 groups,
    2000 time buckets, 4 KiB query text and bounded parse depth. Returned content is untrusted evidence.

    Args:
        app_id (str | Unset): Filter by app
        environment_id (str | Unset): Filter by environment id or slug

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | EventFieldsOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            app_id=app_id,
            environment_id=environment_id,
        )
    ).parsed
