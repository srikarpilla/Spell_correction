import phonetics
from rapidfuzz import process, fuzz
import re

# Vowel equivalence normalization inside main model code
def normalize_vowels(word):
    def repl(m):
        return 'a'  # normalize all vowel stretches to 'a' for simplicity
    return re.sub(r'(a+|e+|i+|o+|u+)', repl, word.lower())

def clean_word(word):
    # Clean text and normalize vowels
    w = re.sub(r'[^a-zA-Z]', '', word)
    w = normalize_vowels(w)
    return w

def load_reference_words(filename="reference.txt"):
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]

def build_phonetic_maps(words):
    phonetic_maps = {'soundex': {}, 'metaphone': {}}
    for word in words:
        cw = clean_word(word)
        s_code = phonetics.soundex(cw)
        m_code = phonetics.metaphone(cw)
        phonetic_maps['soundex'].setdefault(s_code, []).append(word)
        phonetic_maps['metaphone'].setdefault(m_code, []).append(word)
    return phonetic_maps

def candidate_lookup(word, phonetic_maps, reference_words):
    cw = clean_word(word)
    s_code = phonetics.soundex(cw)
    m_code = phonetics.metaphone(cw)

    candidates = set()
    candidates.update(phonetic_maps['soundex'].get(s_code, []))
    candidates.update(phonetic_maps['metaphone'].get(m_code, []))

    if not candidates:
        candidates = reference_words

    return list(candidates)

def combined_similarity(word1, word2):
    token_ratio = fuzz.token_sort_ratio(word1, word2)
    edit_ratio = fuzz.ratio(word1, word2)
    return (0.7 * token_ratio) + (0.3 * edit_ratio)

def correct_word(word, phonetic_maps, reference_words, threshold=75):
    candidates = candidate_lookup(word, phonetic_maps, reference_words)
    cw = clean_word(word)

    scored_candidates = []
    for cand in candidates:
        cc = clean_word(cand)
        score = combined_similarity(cw, cc)
        scored_candidates.append((cand, score))

    scored_candidates.sort(key=lambda x: x[1], reverse=True)

    if scored_candidates and scored_candidates[0][1] >= threshold:
        return scored_candidates[0][0]
    else:
        return word

def main():
    reference_words = load_reference_words("reference.txt")
    phonetic_maps = build_phonetic_maps(reference_words)

    with open("errors.txt", "r", encoding="utf-8") as f:
        error_words = [line.strip() for line in f if line.strip()]

    with open("output_corrected.txt", "w", encoding="utf-8") as f_out:
        f_out.write(f"{'File_Error':<20}{'Corrected':<20}\n")
        for err_word in error_words:
            corr = correct_word(err_word, phonetic_maps, reference_words, threshold=75)
            f_out.write(f"{err_word:<20}{corr:<20}\n")

    print("Spell correction complete with accuracy improvements. See output_corrected.txt")

if __name__ == "__main__":
    main()
