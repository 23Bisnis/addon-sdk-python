import datetime
from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

if TYPE_CHECKING:
    from ..models.reseller_metadata_result_metadata import ResellerMetadataResultMetadata


T = TypeVar("T", bound="ResellerMetadataResult")


@_attrs_define
class ResellerMetadataResult:
    """
    Attributes:
        reseller_id (int):
        metadata (ResellerMetadataResultMetadata):
        updated_at (datetime.datetime):
    """

    reseller_id: int
    metadata: "ResellerMetadataResultMetadata"
    updated_at: datetime.datetime
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        reseller_id = self.reseller_id

        metadata = self.metadata.to_dict()

        updated_at = self.updated_at.isoformat()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reseller_id": reseller_id,
                "metadata": metadata,
                "updated_at": updated_at,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.reseller_metadata_result_metadata import ResellerMetadataResultMetadata

        d = src_dict.copy()
        reseller_id = d.pop("reseller_id")

        metadata = ResellerMetadataResultMetadata.from_dict(d.pop("metadata"))

        updated_at = isoparse(d.pop("updated_at"))

        reseller_metadata_result = cls(
            reseller_id=reseller_id,
            metadata=metadata,
            updated_at=updated_at,
        )

        reseller_metadata_result.additional_properties = d
        return reseller_metadata_result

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
