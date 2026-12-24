from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.find_by_id_order import FindByIdOrder
from ...models.find_output_body import FindOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    id: str,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    order: FindByIdOrder | Unset = FindByIdOrder.OLDEST,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["id"] = id

    params["appId"] = app_id

    params["environmentId"] = environment_id

    params["since"] = since

    params["until"] = until

    json_order: str | Unset = UNSET
    if not isinstance(order, Unset):
        json_order = order.value

    params["order"] = json_order

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/find",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | FindOutputBody:
    if response.is_success:
        response_200 = FindOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | FindOutputBody]:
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
    id: str,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    order: FindByIdOrder | Unset = FindByIdOrder.OLDEST,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[ErrorModel | FindOutputBody]:
    """Find everything that happened to an id

     Start here with only an id: trace, span, request, conversation, session, user, job run, case, or
    your own record (attributes listed in organization recordIdAttributes). Returns the spans, logs,
    errors, activity and case results carrying exactly that id, in time order, across services and
    traces. Empty means nothing you can see carries it.

    Args:
        id (str):
        app_id (str | Unset):
        environment_id (str | Unset):
        since (str | Unset): RFC3339; default 30 days ago, at most 31 before until
        until (str | Unset):
        order (FindByIdOrder | Unset):  Default: FindByIdOrder.OLDEST.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | FindOutputBody]
    """

    kwargs = _get_kwargs(
        id=id,
        app_id=app_id,
        environment_id=environment_id,
        since=since,
        until=until,
        order=order,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    id: str,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    order: FindByIdOrder | Unset = FindByIdOrder.OLDEST,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> ErrorModel | FindOutputBody | None:
    """Find everything that happened to an id

     Start here with only an id: trace, span, request, conversation, session, user, job run, case, or
    your own record (attributes listed in organization recordIdAttributes). Returns the spans, logs,
    errors, activity and case results carrying exactly that id, in time order, across services and
    traces. Empty means nothing you can see carries it.

    Args:
        id (str):
        app_id (str | Unset):
        environment_id (str | Unset):
        since (str | Unset): RFC3339; default 30 days ago, at most 31 before until
        until (str | Unset):
        order (FindByIdOrder | Unset):  Default: FindByIdOrder.OLDEST.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | FindOutputBody
    """

    return sync_detailed(
        client=client,
        id=id,
        app_id=app_id,
        environment_id=environment_id,
        since=since,
        until=until,
        order=order,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    id: str,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    order: FindByIdOrder | Unset = FindByIdOrder.OLDEST,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> Response[ErrorModel | FindOutputBody]:
    """Find everything that happened to an id

     Start here with only an id: trace, span, request, conversation, session, user, job run, case, or
    your own record (attributes listed in organization recordIdAttributes). Returns the spans, logs,
    errors, activity and case results carrying exactly that id, in time order, across services and
    traces. Empty means nothing you can see carries it.

    Args:
        id (str):
        app_id (str | Unset):
        environment_id (str | Unset):
        since (str | Unset): RFC3339; default 30 days ago, at most 31 before until
        until (str | Unset):
        order (FindByIdOrder | Unset):  Default: FindByIdOrder.OLDEST.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | FindOutputBody]
    """

    kwargs = _get_kwargs(
        id=id,
        app_id=app_id,
        environment_id=environment_id,
        since=since,
        until=until,
        order=order,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    id: str,
    app_id: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    since: str | Unset = UNSET,
    until: str | Unset = UNSET,
    order: FindByIdOrder | Unset = FindByIdOrder.OLDEST,
    limit: int | Unset = 50,
    cursor: str | Unset = UNSET,
) -> ErrorModel | FindOutputBody | None:
    """Find everything that happened to an id

     Start here with only an id: trace, span, request, conversation, session, user, job run, case, or
    your own record (attributes listed in organization recordIdAttributes). Returns the spans, logs,
    errors, activity and case results carrying exactly that id, in time order, across services and
    traces. Empty means nothing you can see carries it.

    Args:
        id (str):
        app_id (str | Unset):
        environment_id (str | Unset):
        since (str | Unset): RFC3339; default 30 days ago, at most 31 before until
        until (str | Unset):
        order (FindByIdOrder | Unset):  Default: FindByIdOrder.OLDEST.
        limit (int | Unset):  Default: 50.
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | FindOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            id=id,
            app_id=app_id,
            environment_id=environment_id,
            since=since,
            until=until,
            order=order,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
