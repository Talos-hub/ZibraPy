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
            # Start scanning the directory
            file_paths: list[str] = self.__walker.walk()

        except Exception as exc:
            self.__logger.log_error(exc)
            return False, str(exc)

        if not file_paths:
            return False, "There is no one a file in the folder"

        try:
            # Archive the files
            path_to_archive: str = self.__archiver.start(file_paths)

        except Exception as exc:
            self.__logger.log_error(exc)
            return False, str(exc)

        try:
            if self.__api.check_ping() is not True:
                # If the service is unavailable, preserve the archive locally
                self.__fallback.archive_preservation(path_to_archive)
                msg: str = (
                    "The cloud service is temporarily unavailable, "
                    "please try again later."
                )
                self.__logger.log_warn(msg)
                return False, msg

        except Exception as exc:
            self.__logger.log_error(exc)
            return False, str(exc)

        try:
            # Upload the archive
            self.__api.upload_files(path_to_archive)

        except Exception as exc:
            self.__logger.log_error(exc)
            return False, str(exc)

        return True, None

    @staticmethod
    def _require_not_none(**kwargs: object) -> None:
        # Make sure no dependency was passed as None
        missing = [name for name, value in kwargs.items() if value is None]
        if missing:
            raise ValueError(f"None values for: {', '.join(missing)}")
