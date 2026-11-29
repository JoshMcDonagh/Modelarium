from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from modelarium._java.objects.wrapper_object import WrapperObject

if TYPE_CHECKING:
    from modelarium.entities.attributes.attribute_access_level import AttributeAccessLevel
    from modelarium.entities.attributes.read_only_attribute import ReadOnlyAttribute


class Attribute(ABC, WrapperObject):
    @property
    def name(self) -> str:
        from modelarium._java import to_python
        return to_python(str, self._java_object.name())

    @property
    def is_logged(self) -> bool:
        from modelarium._java import to_python
        return to_python(bool, self._java_object.isLogged())

    @property
    def access_level(self) -> AttributeAccessLevel:
        from modelarium.entities.attributes.attribute_access_level import AttributeAccessLevel
        from modelarium._java import to_python
        return to_python(AttributeAccessLevel, self._java_object.accessLevel())

    def run(self) -> None:
        self._java_object.run()

    @abstractmethod
    def get_as_immutable(self) -> ReadOnlyAttribute:
        pass
