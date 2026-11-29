import pandas as pd

from modelarium.results.read_only.read_only_results_for_entities import ReadOnlyResultsForEntities


class ReadOnlyResultsForAgents(ReadOnlyResultsForEntities):
    @property
    def agent_log_count(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.agentLogCount())

    def attribute_set_log_count(self, agent_name: str) -> int:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(int, self._java_object.attributeSetLogCount(to_java(agent_name)))

    def attribute_log_count(self, agent_name: str, attribute_set_name: str) -> int:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(int, self._java_object.attributeLogCount(to_java(agent_name), to_java(attribute_set_name)))

    def attribute_logs(self, agent_name: str, attribute_set_name: str, attribute_name: str) -> pd.DataFrame:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return self._make_attribute_logs_df(
            attribute_name,
            to_python(list[object], self._java_object.attributeLogs(
                to_java(agent_name),
                to_java(attribute_set_name),
                to_java(attribute_name)
            ))
        )

    def attribute_set_logs(self, agent_name: str, attribute_set_name: str) -> pd.DataFrame:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return self._make_attribute_set_logs_df(to_python(
            dict[str, list[object]],
            self._java_object.attributeSetLogs(to_java(agent_name), to_java(attribute_set_name))
        ))

    def agent_logs(self, agent_name: str) -> pd.DataFrame:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return self._make_entity_logs_df(to_python(
            dict[str, dict[str, list[object]]],
            self._java_object.agentLogs(to_java(agent_name))
        ))

    def all_logs(self) -> pd.DataFrame:
        from modelarium._java import to_python
        all_logs_dict = to_python(dict[str, dict[str, dict[str, list[object]]]], self._java_object.allLogs())

        columns_for_df = {}
        for agent_name, agent_logs_dict in all_logs_dict.items():
            for attribute_set_name, attribute_logs_dict in agent_logs_dict.items():
                for attribute_name, attribute_values in attribute_logs_dict.items():
                    columns_for_df[(agent_name, attribute_set_name, attribute_name)] = pd.Series(attribute_values)

        all_logs_df = pd.DataFrame(columns_for_df)
        all_logs_df.columns = pd.MultiIndex.from_tuples(
            all_logs_df.columns,
            names=["agent", "attribute_set", "attribute"]
        )
        all_logs_df.index.name = "tick"

        return all_logs_df
