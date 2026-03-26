from ultralytics import YOLO
from app.core import config
import logging

class ModelLoader:
    _model = None

    @classmethod
    def get_model(cls):
        if cls._model is None:
            try:
                cls._model = YOLO(config.MODEL_PATH)
                logging.info(f"✓ Model loaded successfully from {config.MODEL_PATH}")
            except Exception as e:
                logging.error(f"✗ Failed to load model: {e}")
                raise e
        return cls._model
