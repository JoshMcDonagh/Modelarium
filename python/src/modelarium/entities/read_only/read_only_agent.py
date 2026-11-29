from __future__ import annotations

from typing import override, TYPE_CHECKING

from modelarium.entities.read_only.read_only_entity import ReadOnlyEntity

if TYPE_CHECKING:
    from modelarium.entities.attributes.sets.read_only.read_only_agent_attribute_set import ReadOnlyAgentAttributeSet


class ReadOnlyAgent(ReadOnlyEntity):
    @override
    def get_attribute_set(self, attribute_set_identifier: int | str) -> ReadOnlyAgentAttributeSet:
        from modelarium.entities.attributes.sets.read_only.read_only_agent_attribute_set import \
            ReadOnlyAgentAttributeSet
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(
            ReadOnlyAgentAttributeSet,
            self._java_object.getAttributeSet(to_java(attribute_set_identifier))
        )

    def is_dead(self) -> bool:
        from modelarium._java import to_python
        return to_python(bool, self._java_object.isDead())
