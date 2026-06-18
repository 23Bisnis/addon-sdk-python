from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.write_audit_log_body_payload import WriteAuditLogBodyPayload


T = TypeVar("T", bound="WriteAuditLogBody")


@_attrs_define
class WriteAuditLogBody:
    """
    Attributes:
        event_type (str): Must start with 'addon.' and contain no whitespace, slashes, or '..'.
        payload (WriteAuditLogBodyPayload): Arbitrary event payload (≤ 16 KiB marshalled).
    """

    event_type: str
    payload: "WriteAuditLogBodyPayload"
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        event_type = self.event_type

        payload = self.payload.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "event_type": event_type,
                "payload": payload,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.write_audit_log_body_payload import WriteAuditLogBodyPayload

        d = src_dict.copy()
        event_type = d.pop("event_type")

        payload = WriteAuditLogBodyPayload.from_dict(d.pop("payload"))

        write_audit_log_body = cls(
            event_type=event_type,
            payload=payload,
        )

        write_audit_log_body.additional_properties = d
        return write_audit_log_body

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
