
import time
import requests
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import make_pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.model_selection import GroupShuffleSplit
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    silhouette_score, davies_bouldin_score
)

def get_json(url, params):
    """Goi API va tu dong thu lai khi gap loi ket noi.
    Tac gia: Tran Anh Quan
    """
    for i in range(3):
        try:
            response = requests.get(url, params=params, timeout=120)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as error:
            print("Loi API, lan thu:", i + 1, error)
            if error.response is not None:
                status = error.response.status_code
                if status not in [408, 429, 500, 502, 503, 504]:
                    raise
            if i == 2:
                raise
            delay = 10
            if error.response is not None:
                retry_after = error.response.headers.get("Retry-After", "")
                if retry_after.isdigit():
                    delay = max(delay, int(retry_after))
            time.sleep(delay)

def fetch_worldbank(url, indicator, year):
    """Thu thap tat ca cac trang du lieu WDI tu World Bank Data360.
    Tac gia: Tran Anh Quan
    """
    rows = []
    skip = 0
    while True:
        result = get_json(url, {
            "DATABASE_ID": "WB_WDI",
            "INDICATOR": indicator,
            "TIME_PERIOD": year,
            "skip": skip
        })
        page_rows = result["value"]
        rows.extend(page_rows)
        skip += len(page_rows)
        if skip >= int(result["count"]):
            break
        assert len(page_rows) > 0, "Data360 tra ve trang rong"
        time.sleep(1)
    return rows

def ghi_nhat_ky(log, buoc, truoc, sau):
    """Ghi lai so dong truoc va sau khi xu ly.
    Tac gia: Hong Mai
    """
    log.append({
        "Buoc xu ly": buoc,
        "So dong truoc": truoc,
        "So dong sau": sau,
        "So dong giam": truoc - sau
    })

def missing_table(df):
    """Thong ke so luong va ty le gia tri thieu.
    Tac gia: Hong Mai
    """
    return pd.DataFrame({
        "So gia tri thieu": df.isnull().sum(),
        "Ty le thieu (%)": df.isnull().mean() * 100
    })

def prepare_data(numeric_features, category_features):
    """Xu ly du lieu thieu va chuan hoa bien.
    Tac gia: Pham Anh Thu
    """
    return ColumnTransformer([
        ("num", make_pipeline(
            SimpleImputer(strategy="median"),
            StandardScaler()
        ), numeric_features),
        ("cat", OneHotEncoder(
            handle_unknown="ignore"
        ), category_features)
    ])

def split_data(df):
    """Chia Train, Validation va Test theo ma app.
    Tac gia: Pham Anh Thu
    """
    splitter = GroupShuffleSplit(n_splits=1, test_size=0.2, random_state=42)
    a, b = next(splitter.split(df, groups=df["app_id"]))
    train_val = df.iloc[a]
    test = df.iloc[b]

    splitter = GroupShuffleSplit(n_splits=1, test_size=0.25, random_state=42)
    a, b = next(splitter.split(train_val, groups=train_val["app_id"]))
    return train_val.iloc[a], train_val.iloc[b], test

def eval_classification(y_true, y_pred):
    """Tinh cac chi so danh gia phan lop (Accuracy, Precision, Recall, F1 Macro).
    Tac gia: Nguyen Ky Duyen
    """
    return {
        "Accuracy": accuracy_score(y_true, y_pred),
        "Precision": precision_score(y_true, y_pred, zero_division=0),
        "Recall": recall_score(y_true, y_pred, zero_division=0),
        "F1_Macro": f1_score(y_true, y_pred, average="macro", zero_division=0)
    }

def eval_clustering(X, k_range=range(2, 7), random_state=42):
    """So sanh K-Means va Hierarchical theo Silhouette va Davies-Bouldin.
    Tac gia: Nguyen Ky Duyen
    """
    rows = []
    for k in k_range:
        km_labels = KMeans(n_clusters=k, random_state=random_state, n_init=10).fit_predict(X)
        rows.append({
            "Model": "KMeans",
            "K": k,
            "Silhouette": silhouette_score(X, km_labels),
            "DBI": davies_bouldin_score(X, km_labels),
            "Min_Cluster_Size": int(pd.Series(km_labels).value_counts().min())
        })
        hc_labels = AgglomerativeClustering(n_clusters=k).fit_predict(X)
        rows.append({
            "Model": "Hierarchical",
            "K": k,
            "Silhouette": silhouette_score(X, hc_labels),
            "DBI": davies_bouldin_score(X, hc_labels),
            "Min_Cluster_Size": int(pd.Series(hc_labels).value_counts().min())
        })
    return pd.DataFrame(rows)
