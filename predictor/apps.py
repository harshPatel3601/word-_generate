import os
import pickle
from django.apps import AppConfig

class PredictorConfig(AppConfig):
    name = "predictor"
    
    model = None
    tokenizer = None
    max_len = None

    def ready(self):
        import tensorflow as tf
        from tensorflow.keras.models import load_model
        # Optimize TensorFlow for low-end CPUs (like Render Free Tier)
        tf.config.threading.set_inter_op_parallelism_threads(1)
        tf.config.threading.set_intra_op_parallelism_threads(1)
        
        # Paths to models
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        models_dir = os.path.join(base_dir, 'predictor', 'ml_models')
        
        model_path = os.path.join(models_dir, 'lstm_model.h5')
        tokenizer_path = os.path.join(models_dir, 'tokenizer.pkl')
        max_len_path = os.path.join(models_dir, 'max_len.pkl')

        # Load models once
        if os.path.exists(model_path) and PredictorConfig.model is None:
            print("Loading LSTM model and assets...")
            PredictorConfig.model = load_model(model_path)
            
            with open(tokenizer_path, 'rb') as f:
                PredictorConfig.tokenizer = pickle.load(f)
                
            with open(max_len_path, 'rb') as f:
                PredictorConfig.max_len = pickle.load(f)
            print("Models loaded successfully!")
