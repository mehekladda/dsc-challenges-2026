"""
wrangling_tasks.py — Production Data Wrangling with Pandas at Scale
Data Science Club (DSC KLE) — Sprint Challenge Week 3

Instructions for Recruits:
1. Update STUDENT_USN with your KLE USN.
2. Complete the functions marked with # TODO:
   - optimize_memory(df)
   - clean_and_impute(df)
   - build_device_pivot(df)
3. Verify your solution locally:
   python verify_submission.py
   or
   pytest test_wrangling.py -v
"""

from typing import Tuple
import pandas as pd
import numpy as np

# ==============================================================================
# RECRUIT IDENTIFIER
# ==============================================================================
STUDENT_USN = "01FE26BCS236"  # e.g., "01FE25BCS122"


def optimize_memory(df: pd.DataFrame) -> Tuple[pd.DataFrame, float]:
   import pandas as pd


def optimize_memory(df: pd.DataFrame):
  before_bytes = df.memory_usage(deep=True).sum()
  opt_df = df.copy()

  for col in ["temperature", "voltage"]:
    if col in opt_df.columns:
      opt_df[col] = opt_df[col].astype("float32")

  if "error_code" in opt_df.columns:
    opt_df["error_code"] = opt_df["error_code"].astype("int16")

  for col in ["status", "operating_mode"]:
    if col in opt_df.columns:
      opt_df[col] = opt_df[col].astype("category")

  after_bytes = opt_df.memory_usage(deep=True).sum()
  pct_reduction = ((before_bytes - after_bytes) / before_bytes) * 100

  return opt_df, pct_reduction

def clean_and_impute(df: pd.DataFrame) -> pd.DataFrame:
  cleaned = df.copy()

  if "timestamp" in cleaned.columns:
    cleaned["timestamp"] = pd.to_datetime(
        cleaned["timestamp"], format="mixed", errors="coerce"
    )

  if "status" in cleaned.columns:
    cleaned["status"] = cleaned["status"].astype(str).str.strip().str.upper()

  cleaned = cleaned.drop_duplicates()

  if "temperature" in cleaned.columns:
    if "device_id" in cleaned.columns:
      cleaned["temperature"] = cleaned.groupby("device_id", observed=False)[
          "temperature"
      ].ffill()
    cleaned["temperature"] = cleaned["temperature"].fillna(
        cleaned["temperature"].median()
    )

  if "voltage" in cleaned.columns:
    if "device_id" in cleaned.columns:
      group_voltage_median = cleaned.groupby("device_id", observed=False)[
          "voltage"
      ].transform("median")
      cleaned["voltage"] = cleaned["voltage"].fillna(group_voltage_median)
    cleaned["voltage"] = cleaned["voltage"].fillna(cleaned["voltage"].median())

  return cleaned
    


def build_device_pivot(df: pd.DataFrame) -> pd.DataFrame:
    pivot = pd.pivot_table(
        df,
        index="operating_mode",
        columns="status",
        values="temperature",
        aggfunc="mean",
        fill_value=0.0,
        observed=False,
    )
    return pivot.round(2)