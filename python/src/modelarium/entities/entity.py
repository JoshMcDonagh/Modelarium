from __future__ import annotations

from abc import ABC, abstractmethod
from typing import TYPE_CHECKING

from modelarium._java.objects.wrapper_object import WrapperObject

if TYPE_CHECKING:
    from modelarium.entities.attributes.sets.attribute_set import AttributeSet
    from modelarium.entities.contexts.context import Context
    from modelarium.entities.logging.entity_log import EntityLog
    from modelarium.entities.read_only.read_only_entity import ReadOnlyEntity


class Entity(ABC, WrapperObject):
    @property
    @abstractmethod
    def context(self) -> Context:
        pass

    @property
    def name(self) -> str:
        from modelarium._java import to_python
        return to_python(str, self._java_object.name())

    @property
    def attribute_set_count(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.attributeSetCount())

    @property
    def attribute_count(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.attributeCount())

    @abstractmethod
    def get_attribute_set(self, attribute_set_id: int | str) -> AttributeSet:
        pass

    def get_log(self) -> EntityLog:
        from modelarium.entities.logging.entity_log import EntityLog
        from modelarium._java import to_python
        return to_python(EntityLog, self._java_object.getLog())

    def run(self) -> None:
        self._java_object.run()

    @abstractmethod
    def get_as_immutable(self) -> ReadOnlyEntity:
        pass
