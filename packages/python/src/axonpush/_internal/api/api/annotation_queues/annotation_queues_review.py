from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.review_input_body import ReviewInputBody
from ...models.review_output_body import ReviewOutputBody
from ...types import UNSET, Response


def _get_kwargs(
    queue_id: str,
    item_id: str,
    *,
    body: ReviewInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/annotation-queues/{queue_id}/items/{item_id}/review".format(
            queue_id=quote(str(queue_id), safe=""),
            item_id=quote(str(item_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | ReviewOutputBody:
    if response.is_success:
        response_200 = ReviewOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | ReviewOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    queue_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReviewInputBody,
) -> Response[ErrorModel | ReviewOutputBody]:
    """Score an item and complete or skip it

    Args:
        queue_id (str):
        item_id (str):
        body (ReviewInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ReviewOutputBody]
    """

    kwargs = _get_kwargs(
        queue_id=queue_id,
        item_id=item_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    queue_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReviewInputBody,
) -> ErrorModel | ReviewOutputBody | None:
    """Score an item and complete or skip it

    Args:
        queue_id (str):
        item_id (str):
        body (ReviewInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ReviewOutputBody
    """

    return sync_detailed(
        queue_id=queue_id,
        item_id=item_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    queue_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReviewInputBody,
) -> Response[ErrorModel | ReviewOutputBody]:
    """Score an item and complete or skip it

    Args:
        queue_id (str):
        item_id (str):
        body (ReviewInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ReviewOutputBody]
    """

    kwargs = _get_kwargs(
        queue_id=queue_id,
        item_id=item_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    queue_id: str,
    item_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReviewInputBody,
) -> ErrorModel | ReviewOutputBody | None:
    """Score an item and complete or skip it

    Args:
        queue_id (str):
        item_id (str):
        body (ReviewInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ReviewOutputBody
    """

    return (
        await asyncio_detailed(
            queue_id=queue_id,
            item_id=item_id,
            client=client,
            body=body,
        )
    ).parsed
