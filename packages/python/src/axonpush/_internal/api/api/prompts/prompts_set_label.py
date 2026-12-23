from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.label_input_body import LabelInputBody
from ...models.prompt_dto import PromptDTO
from ...types import UNSET, Response


def _get_kwargs(
    prompt_id: str,
    label: str,
    *,
    body: LabelInputBody,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/prompts/{prompt_id}/labels/{label}".format(
            prompt_id=quote(str(prompt_id), safe=""),
            label=quote(str(label), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | PromptDTO:
    if response.is_success:
        response_200 = PromptDTO.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | PromptDTO]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    prompt_id: str,
    label: str,
    *,
    client: AuthenticatedClient | Client,
    body: LabelInputBody,
) -> Response[ErrorModel | PromptDTO]:
    """Point a label at a version

    Args:
        prompt_id (str):
        label (str):
        body (LabelInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PromptDTO]
    """

    kwargs = _get_kwargs(
        prompt_id=prompt_id,
        label=label,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    prompt_id: str,
    label: str,
    *,
    client: AuthenticatedClient | Client,
    body: LabelInputBody,
) -> ErrorModel | PromptDTO | None:
    """Point a label at a version

    Args:
        prompt_id (str):
        label (str):
        body (LabelInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PromptDTO
    """

    return sync_detailed(
        prompt_id=prompt_id,
        label=label,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    prompt_id: str,
    label: str,
    *,
    client: AuthenticatedClient | Client,
    body: LabelInputBody,
) -> Response[ErrorModel | PromptDTO]:
    """Point a label at a version

    Args:
        prompt_id (str):
        label (str):
        body (LabelInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PromptDTO]
    """

    kwargs = _get_kwargs(
        prompt_id=prompt_id,
        label=label,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    prompt_id: str,
    label: str,
    *,
    client: AuthenticatedClient | Client,
    body: LabelInputBody,
) -> ErrorModel | PromptDTO | None:
    """Point a label at a version

    Args:
        prompt_id (str):
        label (str):
        body (LabelInputBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PromptDTO
    """

    return (
        await asyncio_detailed(
            prompt_id=prompt_id,
            label=label,
            client=client,
            body=body,
        )
    ).parsed
