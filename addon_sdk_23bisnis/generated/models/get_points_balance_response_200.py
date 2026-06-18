from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.points_balance import PointsBalance


T = TypeVar("T", bound="GetPointsBalanceResponse200")


@_attrs_define
class GetPointsBalanceResponse200:
    """
    Attributes:
        data (PointsBalance):
    """

    data: "PointsBalance"
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        data = self.data.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "data": data,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.points_balance import PointsBalance

        d = src_dict.copy()
        data = PointsBalance.from_dict(d.pop("data"))

        get_points_balance_response_200 = cls(
            data=data,
        )

        get_points_balance_response_200.additional_properties = d
        return get_points_balance_response_200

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
