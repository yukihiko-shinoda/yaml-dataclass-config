from pathlib import Path
import unittest
from unittest.mock import patch

from yamldataclassconfig import build_path

from yourproduct import CONFIG


PATH_CONFIG_FOR_TEST = build_path(Path(__file__).parent.parent / "tests" / "config.yml.dist")


class ConfigurableTestCase(unittest.TestCase):
    def setUp(self) -> None:
        patcher = patch.object(CONFIG, "FILE_PATH", PATH_CONFIG_FOR_TEST)
        patcher.start()
        self.addCleanup(patcher.stop)
        CONFIG.load()
