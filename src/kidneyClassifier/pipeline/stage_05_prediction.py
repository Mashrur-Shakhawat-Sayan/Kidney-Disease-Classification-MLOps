import numpy as np
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image


class PredictionPipeline:
    def __init__(self, filename):
        self.filename = filename
        self.model_path = "artifacts/training/model.h5"

    def predict(self):
        model = load_model(self.model_path)

        test_image = image.load_img(self.filename, target_size=(224, 224))
        test_image = image.img_to_array(test_image)
        test_image = np.expand_dims(test_image, axis=0)
        test_image = test_image / 255.0

        prediction = model.predict(test_image)

        normal_prob = prediction[0][0]
        tumor_prob = prediction[0][1]

        result = np.argmax(prediction, axis=1)[0]

        if result == 0:
            return [{
                "image": "Normal",
                "confidence": round(float(normal_prob) * 100, 2)
            }]
        else:
            return [{
                "image": "Tumor",
                "confidence": round(float(tumor_prob) * 100, 2)
            }]