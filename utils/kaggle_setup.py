"""
Utilidades para descargar datasets de Kaggle.

Prerequisito:
    1. Crear cuenta en https://www.kaggle.com
    2. Ir a Account → API → Create New Token → descarga kaggle.json
    3. Colocar kaggle.json en: ~/.kaggle/kaggle.json (Linux/Mac)
                               C:/Users/<TU_USUARIO>/.kaggle/kaggle.json (Windows)
    4. pip install kaggle
"""

import os
import zipfile
from pathlib import Path


DATA_DIR = Path(__file__).parent.parent / "data"


def download_dataset(dataset_identifier: str, folder_name: str | None = None) -> Path:
    """
    Descarga un dataset de Kaggle y lo extrae en data/<folder_name>.

    Args:
        dataset_identifier: Identificador del dataset.
            - Competition: 'titanic'
            - Dataset público: 'uciml/iris'
        folder_name: Nombre de la subcarpeta destino en data/.
                     Si es None, usa el nombre del dataset.

    Returns:
        Path al directorio con los datos descargados.

    Examples:
        >>> download_dataset('titanic', 'titanic')
        >>> download_dataset('uciml/iris', 'iris')
        >>> download_dataset('mlg-ulb/creditcardfraud', 'credit_fraud')
    """
    import kaggle  # noqa: F401 — valida que kaggle API esté configurada

    dest = DATA_DIR / (folder_name or dataset_identifier.split("/")[-1])
    dest.mkdir(parents=True, exist_ok=True)

    is_competition = "/" not in dataset_identifier

    if is_competition:
        os.system(f"kaggle competitions download -c {dataset_identifier} -p {dest}")
    else:
        os.system(f"kaggle datasets download -d {dataset_identifier} -p {dest}")

    for zip_file in dest.glob("*.zip"):
        with zipfile.ZipFile(zip_file, "r") as z:
            z.extractall(dest)
        zip_file.unlink()

    print(f"Dataset descargado en: {dest}")
    return dest


def list_data_folders() -> list[Path]:
    """Retorna las carpetas de datos disponibles en data/."""
    if not DATA_DIR.exists():
        return []
    return sorted(DATA_DIR.iterdir())


# Datasets de referencia organizados por módulo
DATASETS = {
    # Fase 1 - Supervisado
    "house_prices":     ("house-prices-advanced-regression-techniques", True),
    "car_price":        ("hellbuoy/car-price-prediction", False),
    "insurance":        ("mirichoi0218/insurance", False),
    "bike_sharing":     ("lakshmi25npathi/bike-sharing-dataset", False),
    "energy_efficiency":("elikplim/eergy-efficiency-dataset", False),
    "titanic":          ("titanic", True),
    "iris":             ("uciml/iris", False),
    "sms_spam":         ("uciml/sms-spam-collection-dataset", False),
    "credit_fraud":     ("mlg-ulb/creditcardfraud", False),
    "heart_disease":    ("johnsmith88/heart-disease-dataset", False),
    "telco_churn":      ("blastchar/telco-customer-churn", False),
    "bank_marketing":   ("henriqueyamahata/bank-marketing", False),
    "mnist":            ("hojjatk/mnist-dataset", False),
    # Fase 2 - No Supervisado
    "mall_customers":   ("vjchoudhary7/customer-segmentation-tutorial-in-python", False),
    "wholesale":        ("binovi/wholesale-customers-data-set", False),
    "credit_card_cc":   ("arjunbhasin2013/ccdata", False),
    "breast_cancer":    ("uciml/breast-cancer-wisconsin-data", False),
    "fashion_mnist":    ("zalando-research/fashionmnist", False),
    "network_intrusion":("sampadab17/network-intrusion-detection", False),
    "online_retail":    ("vijayuv/onlineretail", False),
    # Fase 5 - Deep Learning
    "bank_churn":       ("shubh0799/churn-modelling", False),
    "sentiment140":     ("kazanova/sentiment140", False),
    "nlp_disaster":     ("nlp-getting-started", True),
}


if __name__ == "__main__":
    print("Datasets disponibles:")
    for key, (identifier, is_competition) in DATASETS.items():
        tipo = "competition" if is_competition else "dataset"
        print(f"  {key:<20} → {identifier}  [{tipo}]")
    print("\nUso: download_dataset('titanic', 'titanic')")
