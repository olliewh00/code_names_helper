from gensim.models import KeyedVectors
import os 


GLOVE_FILE = '/Users/ryanoliver/Projects/codenames_helper/wiki_giga_2024_50_MFT20_vectors_seed_123_alpha_0.75_eta_0.075_combined.txt'
GENSIM_MODE_FILE = 'glove_50d_gensim.kv'

if not os.path.exists(GENSIM_MODE_FILE):
    print(f"loading file from {GLOVE_FILE}")
    glove = KeyedVectors.load_word2vec_format(GLOVE_FILE, binary=False, limit = 100000, no_header=True)
    glove.save(GENSIM_MODE_FILE)    

    print (f"saved gensim model to {GENSIM_MODE_FILE}")

else:
    print(f"Loading pre-saved Gensim model from {GENSIM_MODE_FILE}...")

    glove = KeyedVectors.load(GENSIM_MODE_FILE)

print(f"Gensim model loaded with {len(glove.index_to_key)} words.")

def generate_clue(words, model):
    try:
        # positive=words finds vectors close to the sum of the input vectors
        result = model.most_similar(positive=words, topn=10)
        return result
    except KeyError as e:
        return f"Word not found: {e}"

if __name__ == "__main__":
    print("\n--- Codenames Helper ---")
    print("Enter words separated by spaces to find a clue (or 'q' to quit).")
    while True:
        user_input = input("> ").strip()
        if user_input.lower() == 'q':
            break
        if not user_input:
            continue
        
        words = user_input.split()
        clues = generate_clue(words, glove)
        
        if isinstance(clues, list):
            print("Top clues:")
            for word, score in clues:
                print(f"  {word}: {score:.4f}")
        else:
            print(clues)


   