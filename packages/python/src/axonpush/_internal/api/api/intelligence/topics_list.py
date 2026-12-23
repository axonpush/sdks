from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.topics_list_source import TopicsListSource
from ...models.topics_output_body import TopicsOutputBody
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    source: TopicsListSource | Unset = TopicsListSource.ASKS,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_source: str | Unset = UNSET
    if not isinstance(source, Unset):
        json_source = source.value

    params["source"] = json_source

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/topics",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | TopicsOutputBody:
    if response.is_success:
        response_200 = TopicsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | TopicsOutputBody]:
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
    source: TopicsListSource | Unset = TopicsListSource.ASKS,
) -> Response[ErrorModel | TopicsOutputBody]:
    """Topics of asks or failures from the latest clustering run

    Args:
        source (TopicsListSource | Unset):  Default: TopicsListSource.ASKS.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | TopicsOutputBody]
    """

    kwargs = _get_kwargs(
        source=source,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    source: TopicsListSource | Unset = TopicsListSource.ASKS,
) -> ErrorModel | TopicsOutputBody | None:
    """Topics of asks or failures from the latest clustering run

    Args:
        source (TopicsListSource | Unset):  Default: TopicsListSource.ASKS.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | TopicsOutputBody
    """

    return sync_detailed(
        client=client,
        source=source,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    source: TopicsListSource | Unset = TopicsListSource.ASKS,
) -> Response[ErrorModel | TopicsOutputBody]:
    """Topics of asks or failures from the latest clustering run

    Args:
        source (TopicsListSource | Unset):  Default: TopicsListSource.ASKS.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | TopicsOutputBody]
    """

    kwargs = _get_kwargs(
        source=source,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    source: TopicsListSource | Unset = TopicsListSource.ASKS,
) -> ErrorModel | TopicsOutputBody | None:
    """Topics of asks or failures from the latest clustering run

    Args:
        source (TopicsListSource | Unset):  Default: TopicsListSource.ASKS.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | TopicsOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            source=source,
        )
    ).parsed
