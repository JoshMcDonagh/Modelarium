from typing import Any, Self

from modelarium._java.objects.convertible_python_object import ConvertiblePythonObject


class WrapperObject(ConvertiblePythonObject):
    def __new__(cls, *args: object, **kwargs: object) -> Self:
        from modelarium import start_jvm
        start_jvm()
        return super().__new__(cls)

    def __init__(self, java_obj) -> None:
        self._java_obj = java_obj

    def __str__(self) -> str:
        from modelarium._java import to_python
        return to_python(str, self._java_object.toString())

    @property
    def _java_object(self) -> Any:
        return self._java_obj
