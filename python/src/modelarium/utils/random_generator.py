import jpype

from modelarium._java.objects.wrapper_object import WrapperObject


class RandomGenerator(WrapperObject):
    def __init__(self, seed: int | None = None) -> None:
        from modelarium._java import java_class
        java_random_generator = java_class("java.util.Random")
        if seed is None:
            super().__init__(java_random_generator())
        else:
            super().__init__(java_random_generator(jpype.JLong(seed)))

    def next_int(self, bound: int | None = None) -> int:
        from modelarium._java import to_python
        if bound is None:
            return to_python(int, self._java_object.nextInt())
        from modelarium._java import to_java
        return to_python(int, self._java_object.nextInt(to_java(bound)))

    def next_double(self) -> float:
        from modelarium._java import to_python
        return to_python(float, self._java_object.nextDouble())

    def next_boolean(self) -> bool:
        from modelarium._java import to_python
        return to_python(bool, self._java_object.nextBoolean())
