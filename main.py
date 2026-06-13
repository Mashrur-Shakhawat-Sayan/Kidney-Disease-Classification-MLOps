from kidneyClassifier.pipeline.stage_01_data_ingestion import (
    DataIngestionTrainingPipeline
)

from kidneyClassifier.pipeline.stage_02_prepare_base_model import (
    PrepareBaseModelTrainingPipeline
)

from kidneyClassifier.pipeline.stage_03_model_training import (
    ModelTrainingPipeline
)

from kidneyClassifier.pipeline.stage_04_model_evaluation import (
    EvaluationPipeline
)

STAGE_NAME = "Data Ingestion Stage"

try:
    print(
        f"\n>>>>>> stage {STAGE_NAME} started <<<<<<\n"
    )
    obj = DataIngestionTrainingPipeline()
    obj.main()
    print(
        f"\n>>>>>> stage {STAGE_NAME} completed <<<<<<\n"
    )

except Exception as e:
    print(e)
    raise e


STAGE_NAME = "Prepare Base Model Stage"

try:
    print(
        f"\n>>>>>> stage {STAGE_NAME} started <<<<<<\n"
    )
    obj = PrepareBaseModelTrainingPipeline()
    obj.main()
    print(
        f"\n>>>>>> stage {STAGE_NAME} completed <<<<<<\n"
    )

except Exception as e:
    print(e)
    raise e


STAGE_NAME = "Model Training Stage"

try:
    print(
        f"\n>>>>>> stage {STAGE_NAME} started <<<<<<\n"
    )
    obj = ModelTrainingPipeline()
    obj.main()
    print(
        f"\n>>>>>> stage {STAGE_NAME} completed <<<<<<\n"
    )

except Exception as e:
    print(e)
    raise e

STAGE_NAME = "Model Evaluation Stage"

try:
    print(
        f"\n>>>>>> stage {STAGE_NAME} started <<<<<<\n"
    )
    obj = EvaluationPipeline()
    obj.main()
    print(
        f"\n>>>>>> stage {STAGE_NAME} completed <<<<<<\n"
    )

except Exception as e:
    print(e)
    raise e