from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from modelarium._java.objects.wrapper_object import WrapperObject

if TYPE_CHECKING:
    from modelarium.entities.attributes.attribute import Attribute
    from modelarium.entities.attributes.events.event import Event
    from modelarium.entities.attributes.routines.routine import Routine
    from modelarium.entities.attributes.properties.property import Property
    from modelarium.entities.logging.attribute_set_log import AttributeSetLog


class AttributeSet(ABC, WrapperObject):
    def __init__(
            self,
            name: str,
            attributes: list[Attribute],
            java_class_name: str
    ) -> None:
        from modelarium._java import java_class
        from modelarium._java import to_java
        super().__init__(java_class(java_class_name)(to_java(name), to_java(attributes)))

    @property
    def name(self) -> str:
        from modelarium._java import to_python
        return to_python(str, self._java_object.name())

    @property
    def size(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.size())

    @abstractmethod
    def get(self, attribute_id: int | str) -> Attribute:
        pass

    @abstractmethod
    def get_event(self, event_id: int | str) -> Event:
        pass

    @abstractmethod
    def get_routine(self, routine_id: int | str) -> Routine:
        pass

    @abstractmethod
    def get_property(self, property_id: int | str) -> Property:
        pass

    def get_log(self) -> AttributeSetLog:
        from modelarium._java import to_python
        from modelarium.entities.logging.attribute_set_log import AttributeSetLog
        return to_python(AttributeSetLog, self._java_object.getLog())
