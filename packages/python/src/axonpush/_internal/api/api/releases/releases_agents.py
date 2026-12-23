from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.error_model import ErrorModel
from ...models.release_agents_output_body import ReleaseAgentsOutputBody
from ...models.releases_agents_window import ReleasesAgentsWindow
from ...types import UNSET, Response, Unset


def _get_kwargs(
    release: str,
    *,
    baseline: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    window: ReleasesAgentsWindow | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["baseline"] = baseline

    params["environmentId"] = environment_id

    json_window: str | Unset = UNSET
    if not isinstance(window, Unset):
        json_window = window.value

    params["window"] = json_window

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/releases/{release}/agents".format(
            release=quote(str(release), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ErrorModel | ReleaseAgentsOutputBody:
    if response.is_success:
        response_200 = ReleaseAgentsOutputBody.from_dict(response.json())

        return response_200

    response_default = ErrorModel.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ErrorModel | ReleaseAgentsOutputBody]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=None
        if response.is_success and not response.content
        else _parse_response(client=client, response=response),
    )


def sync_detailed(
    release: str,
    *,
    client: AuthenticatedClient | Client,
    baseline: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    window: ReleasesAgentsWindow | Unset = UNSET,
) -> Response[ErrorModel | ReleaseAgentsOutputBody]:
    """Compare each agent in a release with a baseline release: models, prompts, tools and versions used,
    and runs, failure rate, latency and cost before and after

    Args:
        release (str):
        baseline (str | Unset): Release to compare with; defaults to the release with agent work
            seen just before this one
        environment_id (str | Unset): Environment slug or id
        window (ReleasesAgentsWindow | Unset): Look-back window (default 30d)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ReleaseAgentsOutputBody]
    """

    kwargs = _get_kwargs(
        release=release,
        baseline=baseline,
        environment_id=environment_id,
        window=window,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    release: str,
    *,
    client: AuthenticatedClient | Client,
    baseline: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    window: ReleasesAgentsWindow | Unset = UNSET,
) -> ErrorModel | ReleaseAgentsOutputBody | None:
    """Compare each agent in a release with a baseline release: models, prompts, tools and versions used,
    and runs, failure rate, latency and cost before and after

    Args:
        release (str):
        baseline (str | Unset): Release to compare with; defaults to the release with agent work
            seen just before this one
        environment_id (str | Unset): Environment slug or id
        window (ReleasesAgentsWindow | Unset): Look-back window (default 30d)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ReleaseAgentsOutputBody
    """

    return sync_detailed(
        release=release,
        client=client,
        baseline=baseline,
        environment_id=environment_id,
        window=window,
    ).parsed


async def asyncio_detailed(
    release: str,
    *,
    client: AuthenticatedClient | Client,
    baseline: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    window: ReleasesAgentsWindow | Unset = UNSET,
) -> Response[ErrorModel | ReleaseAgentsOutputBody]:
    """Compare each agent in a release with a baseline release: models, prompts, tools and versions used,
    and runs, failure rate, latency and cost before and after

    Args:
        release (str):
        baseline (str | Unset): Release to compare with; defaults to the release with agent work
            seen just before this one
        environment_id (str | Unset): Environment slug or id
        window (ReleasesAgentsWindow | Unset): Look-back window (default 30d)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ErrorModel | ReleaseAgentsOutputBody]
    """

    kwargs = _get_kwargs(
        release=release,
        baseline=baseline,
        environment_id=environment_id,
        window=window,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    release: str,
    *,
    client: AuthenticatedClient | Client,
    baseline: str | Unset = UNSET,
    environment_id: str | Unset = UNSET,
    window: ReleasesAgentsWindow | Unset = UNSET,
) -> ErrorModel | ReleaseAgentsOutputBody | None:
    """Compare each agent in a release with a baseline release: models, prompts, tools and versions used,
    and runs, failure rate, latency and cost before and after

    Args:
        release (str):
        baseline (str | Unset): Release to compare with; defaults to the release with agent work
            seen just before this one
        environment_id (str | Unset): Environment slug or id
        window (ReleasesAgentsWindow | Unset): Look-back window (default 30d)

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ErrorModel | ReleaseAgentsOutputBody
    """

    return (
        await asyncio_detailed(
            release=release,
            client=client,
            baseline=baseline,
            environment_id=environment_id,
            window=window,
        )
    ).parsed
