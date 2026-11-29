from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from modelarium._java.objects.protected_constructor_wrapper_object import ProtectedConstructorWrapperObject

if TYPE_CHECKING:
    from modelarium.entities.attributes.events.read_only_event import ReadOnlyEvent
    from modelarium.entities.attributes.properties.read_only_property import ReadOnlyProperty
    from modelarium.entities.attributes.read_only_attribute import ReadOnlyAttribute
    from modelarium.entities.attributes.routines.read_only_routine import ReadOnlyRoutine
    from modelarium.entities.logging.attribute_set_log import AttributeSetLog


class ReadOnlyAttributeSet(ABC, ProtectedConstructorWrapperObject):
    @property
    def name(self) -> str:
        from modelarium._java import to_python
        return to_python(str, self._java_object.name())

    @property
    def size(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.size())

    def get_log(self) -> AttributeSetLog:
        from modelarium._java import to_python
        from modelarium.entities.logging.attribute_set_log import AttributeSetLog
        return to_python(AttributeSetLog, self._java_object.getLog())

    @abstractmethod
    def get(self, attribute_id: int | str) -> ReadOnlyAttribute:
        pass

    @abstractmethod
    def get_event(self, event_id: int | str) -> ReadOnlyEvent:
        pass

    @abstractmethod
    def get_routine(self, routine_id: int | str) -> ReadOnlyRoutine:
        pass

    @abstractmethod
    def get_property(self, property_id: int | str) -> ReadOnlyProperty:
        pass
