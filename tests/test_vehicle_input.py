import tempfile
import unittest
from pathlib import Path

from vehicle_input import REQUIRED_COLUMNS, load_vehicle_sample


class VehicleInputTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = Path(folder.name) / "vehicles.csv"

    def test_missing_file_names_expected_path(self):
        with self.assertRaisesRegex(FileNotFoundError, "Vehicle sample is missing: .*vehicles.csv"):
            load_vehicle_sample(self.path)

    def test_missing_columns_are_reported(self):
        columns = [column for column in REQUIRED_COLUMNS if column not in {"price", "year"}]
        self.path.write_text(",".join(columns) + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "missing required columns: price, year"):
            load_vehicle_sample(self.path)

    def test_empty_files_are_reported(self):
        self.path.write_text("", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Vehicle sample is empty"):
            load_vehicle_sample(self.path)

    def test_header_without_rows_is_reported(self):
        self.path.write_text(",".join(REQUIRED_COLUMNS) + "\n", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "Vehicle sample has no rows"):
            load_vehicle_sample(self.path)

    def test_valid_file_is_loaded(self):
        columns = (*REQUIRED_COLUMNS, "extra")
        record = ["12" if column == "price" else "example" for column in columns]
        self.path.write_text(",".join(columns) + "\n" + ",".join(record) + "\n", encoding="utf-8")
        sample = load_vehicle_sample(self.path)
        self.assertEqual(sample.loc[0, "price"], 12)
        self.assertEqual(sample.loc[0, "extra"], "example")
