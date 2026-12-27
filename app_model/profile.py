"""Reusable facts and summaries for the application's current dataset."""


class DatasetProfile:
    """Keep dataset-inspection operations together around one DataFrame.

    A profile is created after a page has loaded the records from SQLite.  It
    provides the shared facts needed by the dashboard and the AI summary,
    without either feature having to duplicate the same pandas expressions.
    """

    def __init__(self, dataframe):
        self.dataframe = dataframe

    def get_row_count(self):
        """Return the number of records in the dataset."""
        return len(self.dataframe)

    def get_column_names(self):
        """Return column names as ordinary strings for display and prompts."""
        return [str(column) for column in self.dataframe.columns]

    def numeric_columns(self, exclude=()):
        """Return numeric columns, optionally leaving out internal columns."""
        ignored = set(exclude)
        return [
            column
            for column in self.dataframe.select_dtypes(include="number").columns
            if column not in ignored
        ]

    def text_columns(self):
        """Return the non-numeric columns that can be used for grouping."""
        return list(self.dataframe.select_dtypes(exclude="number").columns)

    def missing_values(self):
        """Return only columns that contain missing values and their counts."""
        missing = self.dataframe.isna().sum()
        return {column: int(count) for column, count in missing.items() if count}

    def category_counts(self, column, limit=10):
        """Return the most common non-empty values in one text column."""
        if column not in self.get_column_names():
            raise ValueError(f"Unknown column: {column}")
        return self.dataframe[column].value_counts().head(limit)

    def numeric_summary(self):
        """Return count, mean, minimum and maximum for numeric data."""
        numeric = self.dataframe[self.numeric_columns(exclude=("row_id",))]
        if numeric.empty:
            return None
        return numeric.describe().loc[["count", "mean", "min", "max"]].round(2)
