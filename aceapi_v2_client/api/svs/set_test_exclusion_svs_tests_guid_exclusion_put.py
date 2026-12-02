from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.http_validation_error import HTTPValidationError
from ...models.test_exclusion import TestExclusion
from ...models.test_exclusion_request import TestExclusionRequest
from ...types import Response


def _get_kwargs(
    guid: str,
    *,
    body: TestExclusionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/svs/tests/{guid}/exclusion".format(
            guid=quote(str(guid), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> HTTPValidationError | TestExclusion | None:
    if response.status_code == 200:
        response_200 = TestExclusion.from_dict(response.json())

        return response_200

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[HTTPValidationError | TestExclusion]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    guid: str,
    *,
    client: AuthenticatedClient,
    body: TestExclusionRequest,
) -> Response[HTTPValidationError | TestExclusion]:
    """Set Test Exclusion

     Exclude the test on every platform: from the next coverage refresh it counts toward no
    coverage row and measures no signature, and a run of it can't be registered (422). Its runs,
    decisions and ignores are kept. Excluding it again replaces who, when and why. 422 for a config
    key (an exclusion records who made it).

    Args:
        guid (str):
        body (TestExclusionRequest): Why a test is excluded, as svs:run_manage excludes it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | TestExclusion]
    """

    kwargs = _get_kwargs(
        guid=guid,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    guid: str,
    *,
    client: AuthenticatedClient,
    body: TestExclusionRequest,
) -> HTTPValidationError | TestExclusion | None:
    """Set Test Exclusion

     Exclude the test on every platform: from the next coverage refresh it counts toward no
    coverage row and measures no signature, and a run of it can't be registered (422). Its runs,
    decisions and ignores are kept. Excluding it again replaces who, when and why. 422 for a config
    key (an exclusion records who made it).

    Args:
        guid (str):
        body (TestExclusionRequest): Why a test is excluded, as svs:run_manage excludes it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | TestExclusion
    """

    return sync_detailed(
        guid=guid,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    guid: str,
    *,
    client: AuthenticatedClient,
    body: TestExclusionRequest,
) -> Response[HTTPValidationError | TestExclusion]:
    """Set Test Exclusion

     Exclude the test on every platform: from the next coverage refresh it counts toward no
    coverage row and measures no signature, and a run of it can't be registered (422). Its runs,
    decisions and ignores are kept. Excluding it again replaces who, when and why. 422 for a config
    key (an exclusion records who made it).

    Args:
        guid (str):
        body (TestExclusionRequest): Why a test is excluded, as svs:run_manage excludes it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[HTTPValidationError | TestExclusion]
    """

    kwargs = _get_kwargs(
        guid=guid,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    guid: str,
    *,
    client: AuthenticatedClient,
    body: TestExclusionRequest,
) -> HTTPValidationError | TestExclusion | None:
    """Set Test Exclusion

     Exclude the test on every platform: from the next coverage refresh it counts toward no
    coverage row and measures no signature, and a run of it can't be registered (422). Its runs,
    decisions and ignores are kept. Excluding it again replaces who, when and why. 422 for a config
    key (an exclusion records who made it).

    Args:
        guid (str):
        body (TestExclusionRequest): Why a test is excluded, as svs:run_manage excludes it.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        HTTPValidationError | TestExclusion
    """

    return (
        await asyncio_detailed(
            guid=guid,
            client=client,
            body=body,
        )
    ).parsed
