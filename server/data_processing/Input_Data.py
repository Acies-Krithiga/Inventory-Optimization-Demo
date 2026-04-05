import pandas as pd
import os
from .file_type_enum import FileType
import pickle

def _rename_first_match(df, target, candidates):
    for cand in candidates:
        if cand in df.columns:
            df.rename(columns={cand: target}, inplace=True)
            return True
    return False


def load_file_as_dataframe(file_path, date_col=None):
    ext = os.path.splitext(file_path)[-1].lower()

    try:
    
        reader = FileType.get_reader(ext)
        df = reader(file_path)

        df.columns = (
            df.columns.str.strip()
                      .str.replace(r'\s+', '_', regex=True)
                      .str.replace(r'[\[\]\.]+', '', regex=True)
        )

        if date_col:
            cleaned_date_col = date_col.strip().replace(" ", "_").replace(".", "").replace("[", "").replace("]", "")
            if cleaned_date_col in df.columns:
                df[cleaned_date_col] = pd.to_datetime(df[cleaned_date_col], errors='coerce')
            else:
                print(f"Date column '{cleaned_date_col}' not found. Available columns: {df.columns.tolist()}")

        print(f"File loaded successfully with shape: {df.shape}")

        # Normalize common hierarchy column names when present
        _rename_first_match(df, "DC", ["DC", "DC_ID", "Distribution_Center", "DistributionCenter", "DCCode"])
        _rename_first_match(df, "Warehouse", ["Warehouse", "Warehouse_ID", "WH", "WH_ID"])
        _rename_first_match(df, "Store", ["Store", "Store_ID", "Outlet", "Outlet_ID"])

        # Add prefixes only if the columns exist
        if "DC" in df.columns:
            df["DC"] = "DC_" + df["DC"].astype(str)
        if "Warehouse" in df.columns:
            df["Warehouse"] = "Warehouse_" + df["Warehouse"].astype(str)
        if "Store" in df.columns:
            df["Store"] = "Store_" + df["Store"].astype(str)
        return df

    except Exception as e:
        print(f"Error loading file: {e}")
        return pd.DataFrame()
