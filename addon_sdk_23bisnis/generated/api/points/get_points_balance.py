from http import HTTPStatus
from typing import Any, Dict, Optional, Union, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_points_balance_response_200 import GetPointsBalanceResponse200
from ...types import Response


def _get_kwargs(
    reseller_id: int,
) -> Dict[str, Any]:
    _kwargs: Dict[str, Any] = {
        "method": "get",
        "url": f"/v2/addons/points/balance/{reseller_id}",
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Any, GetPointsBalanceResponse200]]:
    if response.status_code == 200:
        response_200 = GetPointsBalanceResponse200.from_dict(response.json())

        return response_200
    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400
    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401
    if response.status_code == 404:
        response_404 = cast(Any, None)
        return response_404
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Any, GetPointsBalanceResponse200]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    reseller_id: int,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Union[Any, GetPointsBalanceResponse200]]:
    """Get current points balance for a reseller (scope points.read).

    Args:
        reseller_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, GetPointsBalanceResponse200]]
    """

    kwargs = _get_kwargs(
        reseller_id=reseller_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    reseller_id: int,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[Union[Any, GetPointsBalanceResponse200]]:
    """Get current points balance for a reseller (scope points.read).

    Args:
        reseller_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, GetPointsBalanceResponse200]
    """

    return sync_detailed(
        reseller_id=reseller_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    reseller_id: int,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[Union[Any, GetPointsBalanceResponse200]]:
    """Get current points balance for a reseller (scope points.read).

    Args:
        reseller_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, GetPointsBalanceResponse200]]
    """

    kwargs = _get_kwargs(
        reseller_id=reseller_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    reseller_id: int,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[Union[Any, GetPointsBalanceResponse200]]:
    """Get current points balance for a reseller (scope points.read).

    Args:
        reseller_id (int):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, GetPointsBalanceResponse200]
    """

    return (
        await asyncio_detailed(
            reseller_id=reseller_id,
            client=client,
        )
    ).parsed
