from http import HTTPStatus
from typing import Any

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.alert_commonalities import AlertCommonalities
from ...models.commonalities_request import CommonalitiesRequest
from ...models.http_validation_error import HTTPValidationError
from ...types import Response


def _get_kwargs(
    *,
    body: CommonalitiesRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/alerts/commonalities",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AlertCommonalities | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = AlertCommonalities.from_dict(response.json())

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
) -> Response[AlertCommonalities | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: CommonalitiesRequest,
) -> Response[AlertCommonalities | HTTPValidationError]:
    """Alert Commonalities

     Groups the alerts by the observables they share, so an analyst sees which alerts on a page are
    potentially the same activity (the Commonalities panel of the manage page). Only alerts this node
    shows are compared. A POST because the list of alerts can be long; nothing is changed.

    Args:
        body (CommonalitiesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AlertCommonalities | HTTPValidationError]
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
    client: AuthenticatedClient,
    body: CommonalitiesRequest,
) -> AlertCommonalities | HTTPValidationError | None:
    """Alert Commonalities

     Groups the alerts by the observables they share, so an analyst sees which alerts on a page are
    potentially the same activity (the Commonalities panel of the manage page). Only alerts this node
    shows are compared. A POST because the list of alerts can be long; nothing is changed.

    Args:
        body (CommonalitiesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AlertCommonalities | HTTPValidationError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: CommonalitiesRequest,
) -> Response[AlertCommonalities | HTTPValidationError]:
    """Alert Commonalities

     Groups the alerts by the observables they share, so an analyst sees which alerts on a page are
    potentially the same activity (the Commonalities panel of the manage page). Only alerts this node
    shows are compared. A POST because the list of alerts can be long; nothing is changed.

    Args:
        body (CommonalitiesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AlertCommonalities | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: CommonalitiesRequest,
) -> AlertCommonalities | HTTPValidationError | None:
    """Alert Commonalities

     Groups the alerts by the observables they share, so an analyst sees which alerts on a page are
    potentially the same activity (the Commonalities panel of the manage page). Only alerts this node
    shows are compared. A POST because the list of alerts can be long; nothing is changed.

    Args:
        body (CommonalitiesRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AlertCommonalities | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
