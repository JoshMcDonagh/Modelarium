from abc import ABC, abstractmethod
from collections.abc import Iterable
from typing import cast

import jpype

from modelarium._java.objects.wrapper_object import WrapperObject


class AttributeSetLogDatabase(ABC, WrapperObject):
    def __init__(self, database_path: str | None = None) -> None:
        from modelarium._java import java_class
        java_cls = java_class("modelarium.entities.logging.databases.functional.FunctionalAttributeSetLogDatabase")
        connect_logic = jpype.JProxy("java.lang.Runnable", dict={"run": self.connect})
        disconnect_logic = jpype.JProxy("java.lang.Runnable", dict={"run": self.disconnect})
        add_attribute_value_logic = jpype.JProxy(
            "java.util.function.BiConsumer", dict={"accept": self._java_add_attribute_value}
        )
        set_attribute_column_logic = jpype.JProxy(
            "java.util.function.BiConsumer", dict={"accept": self._java_set_attribute_column}
        )
        get_attribute_value_logic = jpype.JProxy(
            "java.util.function.Function", dict={"apply": self._java_get_attribute_column_as_list}
        )

        if database_path is None:
            super().__init__(java_cls(
                connect_logic,
                disconnect_logic,
                add_attribute_value_logic,
                set_attribute_column_logic,
                get_attribute_value_logic
            ))
        else:
            from modelarium._java import to_java
            super().__init__(java_cls(
                to_java(database_path),
                connect_logic,
                disconnect_logic,
                add_attribute_value_logic,
                set_attribute_column_logic,
                get_attribute_value_logic
            ))

    def get_database_path(self) -> str:
        from modelarium._java import to_python
        return to_python(str, self._java_object.getDatabasePath())

    @abstractmethod
    def connect(self) -> None:
        pass

    @abstractmethod
    def disconnect(self) -> None:
        pass

    def _java_add_attribute_value(self, attribute_name: object, java_attribute_value: object) -> None:
        from modelarium._java import to_python
        self.add_attribute_value(to_python(str, attribute_name), to_python(object, java_attribute_value))

    @abstractmethod
    def add_attribute_value(self, attribute_name: str, attribute_value: object) -> None:
        pass

    def _java_set_attribute_column(self, attribute_name: object, java_attribute_values: Iterable[object]) -> None:
        from modelarium._java import to_python
        self.set_attribute_column(to_python(str, attribute_name), to_python(list[object], java_attribute_values))

    @abstractmethod
    def set_attribute_column(self, attribute_name: str, attribute_values: list[object]) -> None:
        pass

    def _java_get_attribute_column_as_list(self, attribute_name: object) -> Iterable[object]:
        from modelarium._java import to_java
        from modelarium._java import to_python
        return cast(Iterable[object], to_java(self.get_attribute_column_as_list(to_python(str, attribute_name))))

    @abstractmethod
    def get_attribute_column_as_list(self, attribute_name: str) -> list[object]:
        pass
