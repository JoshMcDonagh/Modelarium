from __future__ import annotations

from collections.abc import Iterable, Iterator, Callable
from typing import TYPE_CHECKING

import jpype

from modelarium._java.objects.wrapper_object import WrapperObject

if TYPE_CHECKING:
    from modelarium.entities.agent import Agent
    from modelarium.entities.agent_sets.read_only_agent_set import ReadOnlyAgentSet
    from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
    from modelarium.utils.random_generator import RandomGenerator


class AgentSet(Iterable["Agent"], WrapperObject):
    def __init__(self, agents_list: list[Agent] | None = None) -> None:
        from modelarium._java import java_class
        if agents_list is None:
            WrapperObject.__init__(self, java_class("modelarium.entities.agentsets.AgentSet")())
        else:
            from modelarium._java import to_java
            WrapperObject.__init__(self, java_class("modelarium.entities.agentsets.AgentSet")(to_java(agents_list)))

    def __iter__(self) -> Iterator[Agent]:
        from modelarium.entities.agent import Agent
        from modelarium._java import to_python
        for java_agent in self._java_object:
            yield to_python(Agent, java_agent)

    def add(self, agent: Agent | list[Agent] | AgentSet) -> None:
        from modelarium._java import to_java
        self._java_object.add(to_java(agent))

    def add_deep_copy(self, agent: Agent | list[Agent] | AgentSet) -> None:
        from modelarium._java import to_java
        self._java_object.addDeepCopy(to_java(agent))

    def get(self, agent_id: int | str) -> Agent:
        from modelarium.entities.agent import Agent
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(Agent, self._java_object.get(to_java(agent_id)))

    def get_as_list(self) -> list[Agent]:
        from modelarium.entities.agent import Agent
        from modelarium._java import to_python
        return to_python(list[Agent], self._java_object.getAsList())

    @property
    def size(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.size())

    @property
    def is_empty(self) -> bool:
        from modelarium._java import to_python
        return to_python(bool, self._java_object.isEmpty())

    def clear(self) -> None:
        return self._java_object.clear()

    def does_agent_exist(self, agent_name: str) -> bool:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(bool, self._java_object.doesAgentExist(to_java(agent_name)))

    def update(self, other_agent_set: AgentSet, are_deep_copied: bool) -> None:
        from modelarium._java import to_java
        self._java_object.update(to_java(other_agent_set), to_java(are_deep_copied))

    def get_filtered_agents(
            self,
            agent_filter: Callable[[ReadOnlyAgent], bool],
            include_dead_agents: bool = False
    ) -> AgentSet:
        from modelarium.entities.read_only.read_only_agent import ReadOnlyAgent
        from modelarium._java import to_java
        from modelarium._java import to_python

        java_agent_filter = jpype.JProxy(
            "java.util.function.Predicate",
            dict={"test": lambda java_agent: to_java(agent_filter(to_python(ReadOnlyAgent, java_agent)))}
        )

        return to_python(AgentSet, self._java_object.getFilteredAgents(java_agent_filter, to_java(include_dead_agents)))

    def get_random_iterator(self, random_generator: RandomGenerator) -> Iterator[Agent]:
        from modelarium.entities.agent import Agent
        from modelarium._java import to_java
        java_iterator = self._java_object.getRandomIterator(to_java(random_generator))

        from modelarium._java import to_python
        for java_agent in java_iterator:
            yield to_python(Agent, java_agent)

    def get_as_immutable(self) -> ReadOnlyAgentSet:
        from modelarium.entities.agent_sets.read_only_agent_set import ReadOnlyAgentSet
        from modelarium._java import to_python
        return to_python(ReadOnlyAgentSet, self._java_object.getAsImmutable())

    def duplicate(self) -> AgentSet:
        from modelarium._java import to_python
        return to_python(AgentSet, self._java_object.duplicate())
