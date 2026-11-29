from __future__ import annotations

from collections.abc import Iterable, Iterator
from typing import Callable, TYPE_CHECKING

import jpype

from modelarium._java.objects.protected_constructor_wrapper_object import ProtectedConstructorWrapperObject

if TYPE_CHECKING:
    from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
    from modelarium.utils.random_generator import RandomGenerator


class ReadOnlyAgentSet(Iterable["ReadOnlyAgent"], ProtectedConstructorWrapperObject):
    def __iter__(self) -> Iterator[ReadOnlyAgent]:
        from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
        from modelarium._java import to_python
        for java_agent in self._java_object:
            yield to_python(ReadOnlyAgent, java_agent)

    def get(self, agent_id: int | str) -> ReadOnlyAgent:
        from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(ReadOnlyAgent, self._java_object.get(to_java(agent_id)))

    def get_as_list(self) -> list[ReadOnlyAgent]:
        from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
        from modelarium._java import to_python
        return to_python(list[ReadOnlyAgent], self._java_object.getAsList())

    @property
    def size(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.size())

    @property
    def is_empty(self) -> bool:
        from modelarium._java import to_python
        return to_python(bool, self._java_object.isEmpty())

    def does_agent_exist(self, agent_name: str) -> bool:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(bool, self._java_object.doesAgentExist(to_java(agent_name)))

    def get_filtered_agents(
            self,
            agent_filter: Callable[[ReadOnlyAgent], bool],
            include_dead_agents: bool = False
    ) -> ReadOnlyAgentSet:
        from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
        from modelarium._java import to_java
        from modelarium._java import to_python

        java_agent_filter = jpype.JProxy(
            "java.util.function.Predicate",
            dict={"test": lambda java_agent: to_java(agent_filter(to_python(ReadOnlyAgent, java_agent)))}
        )

        return to_python(
            ReadOnlyAgentSet,
            self._java_object.getFilteredAgents(java_agent_filter, to_java(include_dead_agents))
        )

    def get_random_iterator(self, random_generator: RandomGenerator) -> Iterator[ReadOnlyAgent]:
        from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
        from modelarium._java import to_java
        java_iterator = self._java_object.getRandomIterator(to_java(random_generator))

        from modelarium._java import to_python
        for java_agent in java_iterator:
            yield to_python(ReadOnlyAgent, java_agent)
