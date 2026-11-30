from zibrapy.ports import Walker, ApiCloud, Archiver, Fallback, Logger


class Core:
    def __init__(
        self,
        walker: Walker,
        api: ApiCloud,
        archiver: Archiver,
        fallback: Fallback,
        logger: Logger,
    ) -> None:
        self._require_not_none(
            walker=walker,
            api=api,
            archiver=archiver,
            fallback=fallback,
            logger=logger,
        )

        self.__walker = walker
        self.__api = api
        self.__archiver = archiver
        self.__fallback = fallback
        self.__logger = logger

    def run(self) -> tuple[bool, str | None]:
        try:
            files_path: list[str] = self.__walker.walk()

        except Exception as exc:
            self.__logger.log_error(exc)
            return False, exc.__str__()

        if len(files_path) < 1:
            return False, "There is no one a file in the folder"

        return True, None

    @staticmethod
    def _require_not_none(**kwargs: object) -> None:
        """Проверяем то, что нам не подсунули через конструктор None"""
        missing = [name for name, value in kwargs.items() if value is None]
        if missing:
            raise ValueError(f"None values for: {', '.join(missing)}")
