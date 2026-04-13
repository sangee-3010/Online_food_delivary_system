import mlflow

mlflow.set_tracking_uri("sqlite:///mlflow.db")
# set experiment name
mlflow.set_experiment("Demo_Experiment")

# multiple runs
for i in range(3):
    with mlflow.start_run():

        # parameter
        param = i + 1
        mlflow.log_param("param_value", param)

        # dummy metric (just for demo)
        accuracy = param * 10
        mlflow.log_metric("accuracy", accuracy)
        mlflow.log_artifact("mlflow_demo.py")
        print(f"Run {i+1} -> param={param}, accuracy={accuracy}")