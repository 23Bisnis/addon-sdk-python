from http import HTTPStatus
from typing import Any, Dict, Optional, Union, cast

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.write_audit_log_body import WriteAuditLogBody
from ...models.write_audit_log_response_200 import WriteAuditLogResponse200
from ...types import Response


def _get_kwargs(
    *,
    body: WriteAuditLogBody,
    idempotency_key: str,
) -> Dict[str, Any]:
    headers: Dict[str, Any] = {}
    headers["Idempotency-Key"] = idempotency_key

    _kwargs: Dict[str, Any] = {
        "method": "post",
        "url": "/v2/addons/audit_log",
    }

    _body = body.to_dict()

    _kwargs["json"] = _body
    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[Union[Any, WriteAuditLogResponse200]]:
    if response.status_code == 200:
        response_200 = WriteAuditLogResponse200.from_dict(response.json())

        return response_200
    if response.status_code == 400:
        response_400 = cast(Any, None)
        return response_400
    if response.status_code == 401:
        response_401 = cast(Any, None)
        return response_401
    if response.status_code == 413:
        response_413 = cast(Any, None)
        return response_413
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[Union[Any, WriteAuditLogResponse200]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: WriteAuditLogBody,
    idempotency_key: str,
) -> Response[Union[Any, WriteAuditLogResponse200]]:
    """Emit an addon audit log event (scope audit_log.write).

    Args:
        idempotency_key (str):
        body (WriteAuditLogBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, WriteAuditLogResponse200]]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: Union[AuthenticatedClient, Client],
    body: WriteAuditLogBody,
    idempotency_key: str,
) -> Optional[Union[Any, WriteAuditLogResponse200]]:
    """Emit an addon audit log event (scope audit_log.write).

    Args:
        idempotency_key (str):
        body (WriteAuditLogBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, WriteAuditLogResponse200]
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: WriteAuditLogBody,
    idempotency_key: str,
) -> Response[Union[Any, WriteAuditLogResponse200]]:
    """Emit an addon audit log event (scope audit_log.write).

    Args:
        idempotency_key (str):
        body (WriteAuditLogBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Union[Any, WriteAuditLogResponse200]]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: WriteAuditLogBody,
    idempotency_key: str,
) -> Optional[Union[Any, WriteAuditLogResponse200]]:
    """Emit an addon audit log event (scope audit_log.write).

    Args:
        idempotency_key (str):
        body (WriteAuditLogBody):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Union[Any, WriteAuditLogResponse200]
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
