from abc import ABC

import pandas as pd

from modelarium._java.objects.protected_constructor_wrapper_object import ProtectedConstructorWrapperObject


class ReadOnlyResultsForEntities(ABC, ProtectedConstructorWrapperObject):
    @staticmethod
    def _make_attribute_logs_df(attribute_name: str, attribute_logs_list: list[object]) -> pd.DataFrame:
        return pd.DataFrame(attribute_logs_list, columns=[attribute_name]).rename_axis("tick")

    @staticmethod
    def _make_attribute_set_logs_df(attribute_set_logs_dict: dict[str, list[object]]) -> pd.DataFrame:
        return pd.DataFrame({
            attribute_name: pd.Series(attribute_values)
            for attribute_name, attribute_values
            in attribute_set_logs_dict.items()
        })

    @staticmethod
    def _make_entity_logs_df(entity_logs_dict: dict[str, dict[str, list[object]]]) -> pd.DataFrame:
        columns_for_df = {}

        for attribute_set_name, attribute_logs_dict in entity_logs_dict.items():
            for attribute_name, attribute_values in attribute_logs_dict.items():
                columns_for_df[(attribute_set_name, attribute_name)] = pd.Series(attribute_values)

        entity_logs_df = pd.DataFrame(columns_for_df)
        entity_logs_df.columns = pd.MultiIndex.from_tuples(entity_logs_df.columns, names=["attribute_set", "attribute"])
        entity_logs_df.index.name = "tick"

        return entity_logs_df
