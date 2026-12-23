from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.ok_output_body import OkOutputBody
from ...types import UNSET, Response


def _get_kwargs(
    flag_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/admin/abuse-flags/{flag_id}/suspend".format(
            flag_id=quote(str(flag_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | OkOutputBody:
    if response.is_success:
        response_200 = OkOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | OkOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    flag_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorModel | OkOutputBody]:
    """Suspend the flagged organization and mark the flag actioned

    Args:
        flag_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | OkOutputBody]
    """

    kwargs = _get_kwargs(
        flag_id=flag_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    flag_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorModel | OkOutputBody | None:
    """Suspend the flagged organization and mark the flag actioned

    Args:
        flag_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | OkOutputBody
    """

    return sync_detailed(
        flag_id=flag_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    flag_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorModel | OkOutputBody]:
    """Suspend the flagged organization and mark the flag actioned

    Args:
        flag_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | OkOutputBody]
    """

    kwargs = _get_kwargs(
        flag_id=flag_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    flag_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorModel | OkOutputBody | None:
    """Suspend the flagged organization and mark the flag actioned

    Args:
        flag_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | OkOutputBody
    """

    return (
        await asyncio_detailed(
            flag_id=flag_id,
            client=client,
        )
    ).parsed
