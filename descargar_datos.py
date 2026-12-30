"""Descarga Fashion-MNIST desde OpenML y genera el Fashion-MNIST.csv que usa CodigoFinal.py."""
from pathlib import Path

from sklearn.datasets import fetch_openml

X, y = fetch_openml("Fashion-MNIST", version=1, return_X_y=True, as_frame=True)
X.columns = [f"pixel{i}" for i in range(X.shape[1])]  # CodigoFinal.py numera los píxeles desde 0
X["label"] = y.astype(int)
X.to_csv(Path(__file__).with_name("Fashion-MNIST.csv"), index=True)
