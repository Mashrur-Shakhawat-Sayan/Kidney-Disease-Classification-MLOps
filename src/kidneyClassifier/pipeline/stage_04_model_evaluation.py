from kidneyClassifier.config.configuration import ConfigurationManager
from kidneyClassifier.components.model_evaluation import Evaluation


STAGE_NAME = "Model Evaluation Stage"


class EvaluationPipeline:
    def __init__(self):
        pass

    def main(self):
        config = ConfigurationManager()

        evaluation_config = config.get_evaluation_config()

        evaluation = Evaluation(evaluation_config)

        evaluation.evaluation()

        evaluation.log_into_mlflow()


if __name__ == "__main__":
    try:
        print(
            f">>>>>> stage {STAGE_NAME} started <<<<<<"
        )

        obj = EvaluationPipeline()

        obj.main()

        print(
            f">>>>>> stage {STAGE_NAME} completed <<<<<<"
        )

    except Exception as e:
        print(e)
        raise e