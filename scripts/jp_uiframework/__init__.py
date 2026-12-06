"""UI Framework by JonaPoka - entry point. The game imports every top-level package in a .ts4script at startup."""
from jp_uiframework.utils.log import logger

try:
    from jp_uiframework import _modinfo, commands, affordances  # noqa: F401  (import = register)
    from jp_uiframework.utils import updater
    updater.start()
    logger.info("{} v{} loaded", _modinfo.TITLE, _modinfo.VERSION)
except Exception:
    logger.exception("failed to load")
