"""Порты приложения — контракты, от которых зависит прикладная логика.

Конкретные реализации (адаптеры) подключаются снаружи, поэтому ядро
не зависит от файловой системы, архиватора или облачного API.
"""

from typing import Protocol, runtime_checkable


@runtime_checkable
class Walker(Protocol):
    """Обход директории и отбор файлов по расширениям."""

    def walk(self) -> list[str]:
        """Вернуть пути ко всем файлам в папке, включая вложенные."""
        ...


@runtime_checkable
class Archiver(Protocol):
    """Упаковка отобранных файлов в архив."""

    def start(self, paths: list[str]) -> str:
        ...


@runtime_checkable
class Logger(Protocol):
    """Запись сообщений о работе приложения."""

    def log_info(self, msg: str, *args: object) -> None:
        ...

    def log_warn(self, msg: str, *args: object) -> None:
        ...

    def log_error(self, exe: BaseException, *args: object) -> None:
        ...


@runtime_checkable
class ApiCloud(Protocol):
    """Взаимодействие с облачным хранилищем."""

    def check_ping(self) -> bool:
        """Проверить доступность API: True — облако доступно."""
        ...

    def upload_files(self, path_to_file: str) -> None:
        """Загрузить один файл в облако."""
        ...


@runtime_checkable
class Fallback(Protocol):
    """Резервный сценарий, если основная загрузка не удалась."""

    def archive_preservation(self, path_to_file: str) -> str:
        """Сохранить файл локально и вернуть путь к сохранённой копии."""
        ...

    def start(self, api: ApiCloud) -> bool:
        """Повторить отправку через переданный API; True — успех."""
        ...
