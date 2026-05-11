
"""Basic tests."""

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT / "src"))

from data_generator import generate_data
from preprocessing import create_features


def test_data_generation():
    df = generate_data()

    assert len(df) > 0
    assert "demand" in df.columns


def test_preprocessing():
    df = generate_data()
    processed = create_features(df)

    assert "lag_1" in processed.columns
