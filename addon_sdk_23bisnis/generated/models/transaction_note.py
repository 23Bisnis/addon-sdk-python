import datetime
from typing import Any, Dict, List, Type, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

T = TypeVar("T", bound="TransactionNote")


@_attrs_define
class TransactionNote:
    """
    Attributes:
        id (int):
        transaction_id (int):
        note (str):
        created_at (datetime.datetime):
    """

    id: int
    transaction_id: int
    note: str
    created_at: datetime.datetime
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        transaction_id = self.transaction_id

        note = self.note

        created_at = self.created_at.isoformat()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
                "transaction_id": transaction_id,
                "note": note,
                "created_at": created_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        id = d.pop("id")

        transaction_id = d.pop("transaction_id")

        note = d.pop("note")

        created_at = isoparse(d.pop("created_at"))

        transaction_note = cls(
            id=id,
            transaction_id=transaction_id,
            note=note,
            created_at=created_at,
        )

        transaction_note.additional_properties = d
        return transaction_note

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
