from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.checkout_input_body import CheckoutInputBody
from ...models.error_model import ErrorModel
from ...models.link_output_body import LinkOutputBody
from ...types import UNSET, Response


def _get_kwargs(
    *,
    body: CheckoutInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/billing/checkout",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | LinkOutputBody:
    if response.is_success:
        response_201 = LinkOutputBody.from_dict(response.json())

        return response_201

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | LinkOutputBody]:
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
    body: CheckoutInputBody,
) -> Response[ErrorModel | LinkOutputBody]:
    """Start a checkout or change plan

     Returns the hosted checkout for an organisation without a subscription. An organisation that already
    pays has its subscription moved to the plan instead (upgrades are prorated now, downgrades apply
    next period) and gets the billing page back.

    Args:
        body (CheckoutInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | LinkOutputBody]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CheckoutInputBody,
) -> ErrorModel | LinkOutputBody | None:
    """Start a checkout or change plan

     Returns the hosted checkout for an organisation without a subscription. An organisation that already
    pays has its subscription moved to the plan instead (upgrades are prorated now, downgrades apply
    next period) and gets the billing page back.

    Args:
        body (CheckoutInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | LinkOutputBody
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CheckoutInputBody,
) -> Response[ErrorModel | LinkOutputBody]:
    """Start a checkout or change plan

     Returns the hosted checkout for an organisation without a subscription. An organisation that already
    pays has its subscription moved to the plan instead (upgrades are prorated now, downgrades apply
    next period) and gets the billing page back.

    Args:
        body (CheckoutInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | LinkOutputBody]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CheckoutInputBody,
) -> ErrorModel | LinkOutputBody | None:
    """Start a checkout or change plan

     Returns the hosted checkout for an organisation without a subscription. An organisation that already
    pays has its subscription moved to the plan instead (upgrades are prorated now, downgrades apply
    next period) and gets the billing page back.

    Args:
        body (CheckoutInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | LinkOutputBody
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
