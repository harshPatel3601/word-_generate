document.addEventListener('DOMContentLoaded', () => {
    const form = document.getElementById('prediction-form');
    const slider = document.getElementById('num-words');
    const sliderValue = document.getElementById('slider-value');
    const btnText = document.querySelector('.btn-text');
    const btnLoader = document.getElementById('btn-loader');
    const predictBtn = document.getElementById('predict-btn');
    const resultContainer = document.getElementById('result-container');
    const resultText = document.getElementById('result-text');
    const errorContainer = document.getElementById('error-container');
    const errorText = document.getElementById('error-text');

    // Update slider value display
    slider.addEventListener('input', (e) => {
        sliderValue.textContent = e.target.value;
    });

    const tempSlider = document.getElementById('temperature');
    const tempValue = document.getElementById('temp-value');
    if (tempSlider && tempValue) {
        tempSlider.addEventListener('input', (e) => {
            tempValue.textContent = e.target.value;
        });
    }

    form.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const seedText = document.getElementById('seed-text').value.trim();
        const numWords = slider.value;
        const temperature = tempSlider ? tempSlider.value : 0.0;

        if (!seedText) return;

        // UI Reset and Loading State
        errorContainer.classList.add('hidden');
        resultContainer.classList.add('hidden');
        btnText.classList.add('hidden');
        btnLoader.classList.remove('hidden');
        predictBtn.disabled = true;

        // Get CSRF Token
        const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;

        try {
            const response = await fetch('/api/predict/', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    'X-CSRFToken': csrfToken
                },
                body: JSON.stringify({
                    text: seedText,
                    num_words: numWords,
                    temperature: temperature
                })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || 'Something went wrong on the server');
            }

            // Display Success
            resultText.innerHTML = `<strong>${data.result}</strong>`;
            
            if (data.confidence !== undefined) {
                const confColor = data.confidence > 70 ? '#4ade80' : data.confidence > 40 ? '#fbbf24' : '#ef4444';
                resultText.innerHTML += `<br><span style="font-size: 0.9em; color: ${confColor}; margin-top: 10px; display: inline-block;">Average Confidence: ${data.confidence}%</span>`;
            }
            
            resultContainer.classList.remove('hidden');

        } catch (error) {
            // Display Error
            errorText.textContent = error.message;
            errorContainer.classList.remove('hidden');
        } finally {
            // Revert Loading State
            btnText.classList.remove('hidden');
            btnLoader.classList.add('hidden');
            predictBtn.disabled = false;
        }
    });
});
