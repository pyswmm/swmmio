import tempfile
import unittest

from swmmio import Model
from swmmio.tests.data import MODEL_FULL_FEATURES_XY


class TestModel(unittest.TestCase):
    def setUp(self) -> None:
        self.test_dir = tempfile.gettempdir()

    def test_model_instantiates_with_string_path(self):
        model = Model(MODEL_FULL_FEATURES_XY)
        self.assertIsInstance(model, Model)

    def test_model_instantiates_with_path_object(self):
        from pathlib import Path
        model = Model(Path(MODEL_FULL_FEATURES_XY))
        self.assertIsInstance(model, Model)
        