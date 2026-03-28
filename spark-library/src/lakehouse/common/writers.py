def write_parquet(df, path: str, mode: str = "overwrite") -> None:
    df.write.mode(mode).parquet(path)
