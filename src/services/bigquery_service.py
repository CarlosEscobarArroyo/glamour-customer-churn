from pathlib import Path

import pandas as pd
from google.cloud import bigquery


class BigQueryService:
    """Cliente de BigQuery que usa las credenciales predeterminadas de Google."""

    def __init__(self, project_id: str):
        self.client = bigquery.Client(project=project_id)

    def list_tables(self, dataset_id: str) -> list[str]:
        """Lista las tablas de un dataset"""
        tables = self.client.list_tables(dataset_id)
        return [table.table_id for table in tables]

    def query(self, query: str) -> pd.DataFrame:
        """Ejecuta una consulta SQL y retorna un Pandas DataFrame"""
        return self.client.query(query).to_dataframe()

    def read_query(self, sql_path: str | Path) -> pd.DataFrame:
        """Lee un archivo SQL en UTF-8 y devuelve el resultado como un Pandas DataFrame."""
        sql = Path(sql_path).read_text(encoding="utf-8")
        return self.client.query(sql).to_dataframe()

