from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.presets_output_body import PresetsOutputBody
from ...types import UNSET, Response


def _get_kwargs(
    app_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/apps/{app_id}/ingest-rule-presets".format(
            app_id=quote(str(app_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | PresetsOutputBody:
    if response.is_success:
        response_200 = PresetsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | PresetsOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorModel | PresetsOutputBody]:
    """List ready-made ingest rules with an estimate of what each would drop

     Every preset is off until you create a rule that uses it. Estimates count telemetry stored in the
    last 24 hours, so a preset that is already on shows close to nothing here; its rule shows what it
    dropped. Presets never match an error.

    Args:
        app_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PresetsOutputBody]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorModel | PresetsOutputBody | None:
    """List ready-made ingest rules with an estimate of what each would drop

     Every preset is off until you create a rule that uses it. Estimates count telemetry stored in the
    last 24 hours, so a preset that is already on shows close to nothing here; its rule shows what it
    dropped. Presets never match an error.

    Args:
        app_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PresetsOutputBody
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ErrorModel | PresetsOutputBody]:
    """List ready-made ingest rules with an estimate of what each would drop

     Every preset is off until you create a rule that uses it. Estimates count telemetry stored in the
    last 24 hours, so a preset that is already on shows close to nothing here; its rule shows what it
    dropped. Presets never match an error.

    Args:
        app_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | PresetsOutputBody]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ErrorModel | PresetsOutputBody | None:
    """List ready-made ingest rules with an estimate of what each would drop

     Every preset is off until you create a rule that uses it. Estimates count telemetry stored in the
    last 24 hours, so a preset that is already on shows close to nothing here; its rule shows what it
    dropped. Presets never match an error.

    Args:
        app_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | PresetsOutputBody
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
        )
    ).parsed
