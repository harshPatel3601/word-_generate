import numpy as np
from tensorflow.keras.preprocessing.sequence import pad_sequences
from predictor.apps import PredictorConfig

def sample_with_temperature(preds, temperature=1.0):
    """Helper function to sample an index from a probability array."""
    preds = np.asarray(preds).astype('float64')
    if temperature <= 0.01: # Treat very low temp as argmax (deterministic)
        chosen = np.argmax(preds)
        return chosen, preds[chosen]
        
    # Apply temperature
    preds = np.log(preds + 1e-7) / temperature 
    exp_preds = np.exp(preds)
    preds = exp_preds / np.sum(exp_preds)
    
    # Sample from the adjusted distribution
    probas = np.random.multinomial(1, preds, 1)
    chosen_index = np.argmax(probas)
    
    # Return index and its probability
    return chosen_index, preds[chosen_index]

def predict_next_words(seed_text, next_words=3, temperature=0.0):
    model = PredictorConfig.model
    tokenizer = PredictorConfig.tokenizer
    max_len = PredictorConfig.max_len
    
    if model is None:
        return {"error": "Model not loaded"}

    # Cap maximum words to prevent long processing
    next_words = min(max(next_words, 1), 20)
    
    probabilities = []

    for _ in range(next_words):
        sequences = tokenizer.texts_to_sequences([seed_text])
        if not sequences or not sequences[0]:
            break
            
        token_list = sequences[0]
        token_list = pad_sequences([token_list], maxlen=max_len-1, padding='pre')
        
        predicted = model.predict(token_list, verbose=0)[0]
        predicted_word_index, prob = sample_with_temperature(predicted, temperature)
        probabilities.append(prob)
        
        output_word = ""
        for word, index in tokenizer.word_index.items():
            if index == predicted_word_index:
                output_word = word
                break
                
        seed_text += " " + output_word
        
    avg_conf = float(np.mean(probabilities)) if probabilities else 0.0
    
    return {
        "result": seed_text,
        "confidence": round(avg_conf * 100, 2)
    }
