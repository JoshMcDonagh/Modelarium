import pandas as pd

from modelarium.results.read_only.read_only_results_for_entities import ReadOnlyResultsForEntities


class ReadOnlyResultsForEnvironment(ReadOnlyResultsForEntities):
    @property
    def attribute_set_log_count(self) -> int:
        from modelarium._java import to_python
        return to_python(int, self._java_object.attributeSetLogCount())

    def attribute_log_count(self, attribute_set_name: str) -> int:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return to_python(int, self._java_object.attributeLogCount(to_java(attribute_set_name)))

    def attribute_logs(self, attribute_set_name: str, attribute_name: str) -> pd.DataFrame:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return self._make_attribute_logs_df(
            attribute_name,
            to_python(list[object], self._java_object.attributeLogs(
                to_java(attribute_set_name),
                to_java(attribute_name)
            ))
        )

    def attribute_set_logs(self, attribute_set_name: str) -> pd.DataFrame:
        from modelarium._java import to_python
        from modelarium._java import to_java
        return self._make_attribute_set_logs_df(to_python(
            dict[str, list[object]],
            self._java_object.attributeSetLogs(to_java(attribute_set_name))
        ))

    def environment_logs(self) -> pd.DataFrame:
        from modelarium._java import to_python
        return self._make_entity_logs_df(to_python(
            dict[str, dict[str, list[object]]],
            self._java_object.environmentLogs()
        ))
