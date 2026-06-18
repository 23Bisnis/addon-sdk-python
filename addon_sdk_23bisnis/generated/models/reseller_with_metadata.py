from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reseller import Reseller
    from ..models.reseller_with_metadata_metadata_type_0 import ResellerWithMetadataMetadataType0


T = TypeVar("T", bound="ResellerWithMetadata")


@_attrs_define
class ResellerWithMetadata:
    """
    Attributes:
        reseller (Reseller):
        metadata (Union['ResellerWithMetadataMetadataType0', None, Unset]):
    """

    reseller: "Reseller"
    metadata: Union["ResellerWithMetadataMetadataType0", None, Unset] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        from ..models.reseller_with_metadata_metadata_type_0 import ResellerWithMetadataMetadataType0

        reseller = self.reseller.to_dict()

        metadata: Union[Dict[str, Any], None, Unset]
        if isinstance(self.metadata, Unset):
            metadata = UNSET
        elif isinstance(self.metadata, ResellerWithMetadataMetadataType0):
            metadata = self.metadata.to_dict()
        else:
            metadata = self.metadata

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "reseller": reseller,
            }
        )
        if metadata is not UNSET:
            field_dict["metadata"] = metadata

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.reseller import Reseller
        from ..models.reseller_with_metadata_metadata_type_0 import ResellerWithMetadataMetadataType0

        d = src_dict.copy()
        reseller = Reseller.from_dict(d.pop("reseller"))

        def _parse_metadata(data: object) -> Union["ResellerWithMetadataMetadataType0", None, Unset]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                metadata_type_0 = ResellerWithMetadataMetadataType0.from_dict(data)

                return metadata_type_0
            except:  # noqa: E722
                pass
            return cast(Union["ResellerWithMetadataMetadataType0", None, Unset], data)

        metadata = _parse_metadata(d.pop("metadata", UNSET))

        reseller_with_metadata = cls(
            reseller=reseller,
            metadata=metadata,
        )

        reseller_with_metadata.additional_properties = d
        return reseller_with_metadata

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
