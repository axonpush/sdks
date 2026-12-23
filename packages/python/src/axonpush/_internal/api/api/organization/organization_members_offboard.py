from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.offboard_member_input_body import OffboardMemberInputBody
from ...models.offboard_member_output_body import OffboardMemberOutputBody
from ...types import UNSET, Response


def _get_kwargs(
    org_id: str,
    user_id: str,
    *,
    body: OffboardMemberInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/organizations/{org_id}/members/{user_id}/offboard".format(
            org_id=quote(str(org_id), safe=""),
            user_id=quote(str(user_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | OffboardMemberOutputBody:
    if response.is_success:
        response_200 = OffboardMemberOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | OffboardMemberOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    org_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: OffboardMemberInputBody,
) -> Response[ErrorModel | OffboardMemberOutputBody]:
    """Remove a member or make them a client, deciding what happens to each API key

    Args:
        org_id (str):
        user_id (str):
        body (OffboardMemberInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | OffboardMemberOutputBody]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        user_id=user_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    org_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: OffboardMemberInputBody,
) -> ErrorModel | OffboardMemberOutputBody | None:
    """Remove a member or make them a client, deciding what happens to each API key

    Args:
        org_id (str):
        user_id (str):
        body (OffboardMemberInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | OffboardMemberOutputBody
    """

    return sync_detailed(
        org_id=org_id,
        user_id=user_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    org_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: OffboardMemberInputBody,
) -> Response[ErrorModel | OffboardMemberOutputBody]:
    """Remove a member or make them a client, deciding what happens to each API key

    Args:
        org_id (str):
        user_id (str):
        body (OffboardMemberInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | OffboardMemberOutputBody]
    """

    kwargs = _get_kwargs(
        org_id=org_id,
        user_id=user_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    org_id: str,
    user_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: OffboardMemberInputBody,
) -> ErrorModel | OffboardMemberOutputBody | None:
    """Remove a member or make them a client, deciding what happens to each API key

    Args:
        org_id (str):
        user_id (str):
        body (OffboardMemberInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | OffboardMemberOutputBody
    """

    return (
        await asyncio_detailed(
            org_id=org_id,
            user_id=user_id,
            client=client,
            body=body,
        )
    ).parsed
