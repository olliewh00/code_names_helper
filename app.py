from flask import Flask, render_template, request
from gensim.models import KeyedVectors
import numpy as np
import os

app = Flask(__name__)

# --- Model Loading ---
# Global variable to store the loaded model
MODEL = None
GENSIM_MODEL_FILE = 'glove_50d_gensim.kv'
RISK_THRESHOLD = 0.5  # Similarity score above this is too risky

def load_model():
    """Load the KeyedVectors model only once when the app starts."""
    global MODEL
    if not os.path.exists(GENSIM_MODEL_FILE):
        print(f"Error: Model file {GENSIM_MODEL_FILE} not found.")
        return

    print(f"Loading model from {GENSIM_MODEL_FILE}...")
    try:
        MODEL = KeyedVectors.load(GENSIM_MODEL_FILE)
        print("Model loaded successfully!")
    except Exception as e:
        print(f"ERROR: Failed to load model: {e}")

@app.route('/', methods=['GET', 'POST'])
def index():
    """Handles the main page and clue generation logic."""
    clues = []
    
    if request.method == 'POST':
        # Get data from the web form
        target_words_str = request.form.get('target_words', '').lower()
        enemy_words_str = request.form.get('enemy_words', '').lower()
        assassin_word_str = request.form.get('assassin_word', '').lower()

        # Split input strings into lists, filtering out empty entries
        target_words = [w.strip() for w in target_words_str.split(',') if w.strip()]
        enemy_words = [w.strip() for w in enemy_words_str.split(',') if w.strip()]
        assassin_word = assassin_word_str.strip()
        
        # --- Core Clue Generation Logic ---
        if target_words and MODEL:
            try:
                # 1. Get vectors for all target words that are in the vocabulary
                target_vectors = [MODEL[word] for word in target_words if word in MODEL]
                
                if target_vectors:
                    # 2. Calculate the Clue Vector (Centroid)
                    clue_vector = np.mean(target_vectors, axis=0)
                    
                    # 3. Find 20 potential candidates
                    candidates = MODEL.most_similar(positive=[clue_vector], topn=20)
                    
                    # 4. Filter for Safety and format the results
                    for clue, target_similarity in candidates:
                        # Skip if the clue is one of the target words (or very close variations)
                        if clue in target_words:
                            continue
                        
                        max_risk = 0
                        is_safe = True
                        
                        # Check against ALL bad words (enemy and assassin)
                        bad_words = enemy_words + [assassin_word]
                        # Filter out empty strings from bad_words
                        bad_words = [w for w in bad_words if w]

                        for bad_word in bad_words:
                            if bad_word in MODEL:
                                risk_score = MODEL.similarity(clue, bad_word)
                                max_risk = max(max_risk, risk_score)
                                
                                if risk_score >= RISK_THRESHOLD:
                                    is_safe = False
                                    break # Stop checking if one is already too risky

                        if is_safe:
                            clues.append({
                                'clue': clue.capitalize(),
                                'target_sim': f"{target_similarity:.4f}",
                                'max_risk': f"{max_risk:.4f}",
                                'safe': True
                            })
                        
                else:
                    clues.append({'clue': "None of the target words were found in the vocabulary.", 'safe': False})
                    
            except KeyError as e:
                clues.append({'clue': f"Error: A word was not found in the model vocabulary. ({e})", 'safe': False})


    # Render the template, passing the results
    return render_template('index.html', clues=clues)

if __name__ == '__main__':
    load_model() # Load the model before the server starts serving requests
    # Set debug=True for development, change to False for production
    app.run(debug=True, port=5000)