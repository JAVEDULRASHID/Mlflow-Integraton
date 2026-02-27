import mlflow

def load_data():
    mlflow.set_tracking_uri("http://localhost:5000")
    mlflow.set_experiment("MLflow_Integration_Experiment")

    # Start a run
    with mlflow.start_run():
        mlflow.log_param("data_source", "load_data.py")
        # Simulate loading data
        data = {"feature1": [1, 2, 3], "feature2": [4, 5, 6], "target": [0, 1, 0]}
        mlflow.log_metric("data_loaded", len(data["feature1"]))
        return data

if __name__ == "__main__":
    load_data()