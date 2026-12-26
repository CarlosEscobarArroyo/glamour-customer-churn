from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from unittest.mock import patch

import pandas as pd

from src.services.bigquery_service import BigQueryService


class TestBigQueryService(TestCase):
    @patch("src.services.bigquery_service.bigquery.Client")
    def test_read_query(self, client_class):
        client = client_class.return_value
        expected = pd.DataFrame({"ciudad": ["Huánuco"]})
        client.query.return_value.to_dataframe.return_value = expected
        service = BigQueryService("proyecto-prueba")
        client_class.assert_called_once_with(project="proyecto-prueba")

        with TemporaryDirectory() as directory:
            path = Path(directory) / "ciudades.sql"
            sql = "SELECT 'Huánuco' AS ciudad"
            path.write_text(sql, encoding="utf-8")
            for source in (path, str(path)):
                with self.subTest(source=source):
                    client.reset_mock()
                    result = service.read_query(source)
                    client.query.assert_called_once_with(sql)
                    pd.testing.assert_frame_equal(result, expected)

    @patch("src.services.bigquery_service.bigquery.Client")
    def test_missing_file_skips_query(self, client_class):
        service = BigQueryService("proyecto-prueba")
        with TemporaryDirectory() as directory, self.assertRaises(FileNotFoundError):
            service.read_query(Path(directory) / "missing.sql")
        client_class.return_value.query.assert_not_called()
