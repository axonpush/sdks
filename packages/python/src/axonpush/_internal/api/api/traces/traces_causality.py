from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.causality_output_body import CausalityOutputBody
from ...models.error_model import ErrorModel
from ...types import UNSET, Response, Unset


def _get_kwargs(
    trace_id: str,
    *,
    depth: int | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["depth"] = depth

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/traces/{trace_id}/causality".format(
            trace_id=quote(str(trace_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> CausalityOutputBody | ErrorModel:
    if response.is_success:
        response_200 = CausalityOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[CausalityOutputBody | ErrorModel]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    trace_id: str,
    *,
    client: AuthenticatedClient | Client,
    depth: int | Unset = UNSET,
) -> Response[CausalityOutputBody | ErrorModel]:
    """Follow caused-by and led-to links from a trace across agents, for a timeline or graph

     Walks OTLP span links and nova.caused_by attributes in both directions up to depth links away. Edges
    point from cause to effect.

    Args:
        trace_id (str):
        depth (int | Unset): How many links to follow each way (default 3)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CausalityOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        depth=depth,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    trace_id: str,
    *,
    client: AuthenticatedClient | Client,
    depth: int | Unset = UNSET,
) -> CausalityOutputBody | ErrorModel | None:
    """Follow caused-by and led-to links from a trace across agents, for a timeline or graph

     Walks OTLP span links and nova.caused_by attributes in both directions up to depth links away. Edges
    point from cause to effect.

    Args:
        trace_id (str):
        depth (int | Unset): How many links to follow each way (default 3)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CausalityOutputBody | ErrorModel
    """

    return sync_detailed(
        trace_id=trace_id,
        client=client,
        depth=depth,
    ).parsed


async def asyncio_detailed(
    trace_id: str,
    *,
    client: AuthenticatedClient | Client,
    depth: int | Unset = UNSET,
) -> Response[CausalityOutputBody | ErrorModel]:
    """Follow caused-by and led-to links from a trace across agents, for a timeline or graph

     Walks OTLP span links and nova.caused_by attributes in both directions up to depth links away. Edges
    point from cause to effect.

    Args:
        trace_id (str):
        depth (int | Unset): How many links to follow each way (default 3)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CausalityOutputBody | ErrorModel]
    """

    kwargs = _get_kwargs(
        trace_id=trace_id,
        depth=depth,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    trace_id: str,
    *,
    client: AuthenticatedClient | Client,
    depth: int | Unset = UNSET,
) -> CausalityOutputBody | ErrorModel | None:
    """Follow caused-by and led-to links from a trace across agents, for a timeline or graph

     Walks OTLP span links and nova.caused_by attributes in both directions up to depth links away. Edges
    point from cause to effect.

    Args:
        trace_id (str):
        depth (int | Unset): How many links to follow each way (default 3)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CausalityOutputBody | ErrorModel
    """

    return (
        await asyncio_detailed(
            trace_id=trace_id,
            client=client,
            depth=depth,
        )
    ).parsed
