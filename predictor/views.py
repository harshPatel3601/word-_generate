import json
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from predictor.services import predict_next_words
from predictor.apps import PredictorConfig

@ensure_csrf_cookie
def index(request):
    """Serve the main frontend application."""
    return render(request, "predictor/index.html")

def analytics_page(request):
    """Serve the analytics dashboard."""
    return render(request, "predictor/analytics.html")

def predict_api(request):
    """API endpoint to handle word prediction requests."""
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            seed_text = data.get("text", "").strip()
            num_words = int(data.get("num_words", 3))
            temperature = float(data.get("temperature", 0.0))
            
            if not seed_text:
                return JsonResponse({"error": "No text provided"}, status=400)
                
            
            # Predict
            result = predict_next_words(seed_text, num_words, temperature)
            
            return JsonResponse(result)
            
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
            
    return JsonResponse({"error": "Method not allowed"}, status=405)

def analytics_api(request):
    """Return dataset analytics from the tokenizer."""
    if PredictorConfig.tokenizer is None:
        return JsonResponse({"error": "Tokenizer not loaded"}, status=500)
        
    tokenizer = PredictorConfig.tokenizer
    vocab_size = len(tokenizer.word_index)
    
    # Get top 20 words
    if hasattr(tokenizer, 'word_counts') and tokenizer.word_counts:
        sorted_words = sorted(tokenizer.word_counts.items(), key=lambda x: x[1], reverse=True)
        top_20 = [{"word": word, "count": count} for word, count in sorted_words[:20]]
    else:
        top_20 = []
        
    return JsonResponse({
        "vocab_size": vocab_size,
        "top_words": top_20
    })
