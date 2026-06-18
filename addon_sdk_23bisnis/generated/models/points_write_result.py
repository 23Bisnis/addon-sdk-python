from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.points_write_result_status import PointsWriteResultStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="PointsWriteResult")


@_attrs_define
class PointsWriteResult:
    """
    Attributes:
        status (PointsWriteResultStatus):
        ledger_id (Union[Unset, int]):
        balance (Union[Unset, int]):
    """

    status: PointsWriteResultStatus
    ledger_id: Union[Unset, int] = UNSET
    balance: Union[Unset, int] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        status = self.status.value

        ledger_id = self.ledger_id

        balance = self.balance

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "status": status,
            }
        )
        if ledger_id is not UNSET:
            field_dict["ledger_id"] = ledger_id
        if balance is not UNSET:
            field_dict["balance"] = balance

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        status = PointsWriteResultStatus(d.pop("status"))

        ledger_id = d.pop("ledger_id", UNSET)

        balance = d.pop("balance", UNSET)

        points_write_result = cls(
            status=status,
            ledger_id=ledger_id,
            balance=balance,
        )

        points_write_result.additional_properties = d
        return points_write_result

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
