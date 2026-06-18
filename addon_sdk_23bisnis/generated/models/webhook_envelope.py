import datetime
from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.webhook_envelope_payload import WebhookEnvelopePayload


T = TypeVar("T", bound="WebhookEnvelope")


@_attrs_define
class WebhookEnvelope:
    """
    Attributes:
        event_id (str):
        event_type (str):
        install_id (int):
        tenant_id (int):
        occurred_at (datetime.datetime):
        payload (WebhookEnvelopePayload):
    """

    event_id: str
    event_type: str
    install_id: int
    tenant_id: int
    occurred_at: datetime.datetime
    payload: "WebhookEnvelopePayload"
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        event_id = self.event_id

        event_type = self.event_type

        install_id = self.install_id

        tenant_id = self.tenant_id

        occurred_at = self.occurred_at.isoformat()

        payload = self.payload.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "event_id": event_id,
                "event_type": event_type,
                "install_id": install_id,
                "tenant_id": tenant_id,
                "occurred_at": occurred_at,
                "payload": payload,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.webhook_envelope_payload import WebhookEnvelopePayload

        d = src_dict.copy()
        event_id = d.pop("event_id")

        event_type = d.pop("event_type")

        install_id = d.pop("install_id")

        tenant_id = d.pop("tenant_id")

        occurred_at = isoparse(d.pop("occurred_at"))

        payload = WebhookEnvelopePayload.from_dict(d.pop("payload"))

        webhook_envelope = cls(
            event_id=event_id,
            event_type=event_type,
            install_id=install_id,
            tenant_id=tenant_id,
            occurred_at=occurred_at,
            payload=payload,
        )

        webhook_envelope.additional_properties = d
        return webhook_envelope

    @property
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
