from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.scores_output_body import ScoresOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    trace_id: str | Unset = UNSET,
    span_id: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
    name: str | Unset = UNSET,
    source: str | Unset = UNSET,
    config_id: str | Unset = UNSET,
    queue_id: str | Unset = UNSET,
    evaluator_id: str | Unset = UNSET,
    experiment_id: str | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["traceId"] = trace_id

    params["spanId"] = span_id

    params["sessionId"] = session_id

    params["name"] = name

    params["source"] = source

    params["configId"] = config_id

    params["queueId"] = queue_id

    params["evaluatorId"] = evaluator_id

    params["experimentId"] = experiment_id

    params["before"] = before

    params["limit"] = limit

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/scores",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | ScoresOutputBody:
    if response.is_success:
        response_200 = ScoresOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | ScoresOutputBody]:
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
    trace_id: str | Unset = UNSET,
    span_id: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
    name: str | Unset = UNSET,
    source: str | Unset = UNSET,
    config_id: str | Unset = UNSET,
    queue_id: str | Unset = UNSET,
    evaluator_id: str | Unset = UNSET,
    experiment_id: str | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ErrorModel | ScoresOutputBody]:
    """List scores by trace, span, session, name, source, queue, evaluator or experiment

    Args:
        trace_id (str | Unset):
        span_id (str | Unset):
        session_id (str | Unset):
        name (str | Unset):
        source (str | Unset): api, eval or annotation
        config_id (str | Unset):
        queue_id (str | Unset):
        evaluator_id (str | Unset):
        experiment_id (str | Unset):
        before (str | Unset): Only scores created before this RFC3339 time, for paging
        limit (int | Unset): Default 100

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ScoresOutputBody]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        span_id=span_id,
        session_id=session_id,
        name=name,
        source=source,
        config_id=config_id,
        queue_id=queue_id,
        evaluator_id=evaluator_id,
        experiment_id=experiment_id,
        before=before,
        limit=limit,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    trace_id: str | Unset = UNSET,
    span_id: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
    name: str | Unset = UNSET,
    source: str | Unset = UNSET,
    config_id: str | Unset = UNSET,
    queue_id: str | Unset = UNSET,
    evaluator_id: str | Unset = UNSET,
    experiment_id: str | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ErrorModel | ScoresOutputBody | None:
    """List scores by trace, span, session, name, source, queue, evaluator or experiment

    Args:
        trace_id (str | Unset):
        span_id (str | Unset):
        session_id (str | Unset):
        name (str | Unset):
        source (str | Unset): api, eval or annotation
        config_id (str | Unset):
        queue_id (str | Unset):
        evaluator_id (str | Unset):
        experiment_id (str | Unset):
        before (str | Unset): Only scores created before this RFC3339 time, for paging
        limit (int | Unset): Default 100

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ScoresOutputBody
    """

    return sync_detailed(
        client=client,
        trace_id=trace_id,
        span_id=span_id,
        session_id=session_id,
        name=name,
        source=source,
        config_id=config_id,
        queue_id=queue_id,
        evaluator_id=evaluator_id,
        experiment_id=experiment_id,
        before=before,
        limit=limit,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    trace_id: str | Unset = UNSET,
    span_id: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
    name: str | Unset = UNSET,
    source: str | Unset = UNSET,
    config_id: str | Unset = UNSET,
    queue_id: str | Unset = UNSET,
    evaluator_id: str | Unset = UNSET,
    experiment_id: str | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> Response[ErrorModel | ScoresOutputBody]:
    """List scores by trace, span, session, name, source, queue, evaluator or experiment

    Args:
        trace_id (str | Unset):
        span_id (str | Unset):
        session_id (str | Unset):
        name (str | Unset):
        source (str | Unset): api, eval or annotation
        config_id (str | Unset):
        queue_id (str | Unset):
        evaluator_id (str | Unset):
        experiment_id (str | Unset):
        before (str | Unset): Only scores created before this RFC3339 time, for paging
        limit (int | Unset): Default 100

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ScoresOutputBody]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        span_id=span_id,
        session_id=session_id,
        name=name,
        source=source,
        config_id=config_id,
        queue_id=queue_id,
        evaluator_id=evaluator_id,
        experiment_id=experiment_id,
        before=before,
        limit=limit,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    trace_id: str | Unset = UNSET,
    span_id: str | Unset = UNSET,
    session_id: str | Unset = UNSET,
    name: str | Unset = UNSET,
    source: str | Unset = UNSET,
    config_id: str | Unset = UNSET,
    queue_id: str | Unset = UNSET,
    evaluator_id: str | Unset = UNSET,
    experiment_id: str | Unset = UNSET,
    before: str | Unset = UNSET,
    limit: int | Unset = UNSET,
) -> ErrorModel | ScoresOutputBody | None:
    """List scores by trace, span, session, name, source, queue, evaluator or experiment

    Args:
        trace_id (str | Unset):
        span_id (str | Unset):
        session_id (str | Unset):
        name (str | Unset):
        source (str | Unset): api, eval or annotation
        config_id (str | Unset):
        queue_id (str | Unset):
        evaluator_id (str | Unset):
        experiment_id (str | Unset):
        before (str | Unset): Only scores created before this RFC3339 time, for paging
        limit (int | Unset): Default 100

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ScoresOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            trace_id=trace_id,
            span_id=span_id,
            session_id=session_id,
            name=name,
            source=source,
            config_id=config_id,
            queue_id=queue_id,
            evaluator_id=evaluator_id,
            experiment_id=experiment_id,
            before=before,
            limit=limit,
        )
    ).parsed
