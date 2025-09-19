import random
import string

# Common syllables for Hindi/Marathi-style words in English script
syllables = [
    'aa', 'ee', 'oo', 'uu', 'ai', 'au', 'an', 'am', 'in', 'im',
    'ra', 'ma', 'na', 'pa', 'ta', 'ka', 'ga', 'ba', 'da', 'sa',
    'ri', 'mi', 'ni', 'pi', 'ti', 'ki', 'gi', 'bi', 'di', 'si',
    'ram', 'kam', 'sam', 'nam', 'pat', 'tat', 'kat', 'gat', 'bat',
    'pra', 'kra', 'sra', 'dra', 'gra', 'tra'
]

# Vowel patterns for stretching/reduction
vowel_variations = {
    'a': ['aa', 'a', 'au', 'o'],
    'i': ['ee', 'i', 'ei'],
    'u': ['oo', 'u', 'uu'],
    'e': ['ee', 'e', 'ai'],
    'o': ['oo', 'o', 'au']
}

def generate_word(min_length=3, max_length=10):
    """Generate a random Hindi/Marathi-style word."""
    length = random.randint(min_length, max_length)
    word = ''
    while len(word) < length:
        word += random.choice(syllables)
    return word[:length].capitalize()

def generate_reference_words(num_words=5000):
    """Generate unique reference words."""
    words = set()
    while len(words) < num_words:
        word = generate_word()
        if len(word) >= 3:  # Ensure minimum length
            words.add(word)
    return sorted(list(words))

def introduce_typo(word):
    """Introduce a typographical error."""
    if not word:
        return word
    method = random.choice(['swap', 'delete', 'insert', 'replace'])
    word = word.lower()
    if len(word) < 2 and method in ['swap', 'delete']:
        method = 'insert'
    
    pos = random.randint(0, len(word) - 1)
    if method == 'swap' and len(word) > 1:
        pos = random.randint(0, len(word) - 2)
        word = word[:pos] + word[pos + 1] + word[pos] + word[pos + 2:]
    elif method == 'delete' and len(word) > 1:
        word = word[:pos] + word[pos + 1:]
    elif method == 'insert':
        word = word[:pos] + random.choice(string.ascii_lowercase) + word[pos:]
    elif method == 'replace':
        word = word[:pos] + random.choice(string.ascii_lowercase) + word[pos + 1:]
    return word

def introduce_phonetic_error(word):
    """Introduce a phonetic deviation."""
    word = word.lower()
    for vowel, variants in vowel_variations.items():
        if vowel in word:
            word = word.replace(vowel, random.choice(variants), 1)
    return word

def introduce_case_variation(word):
    """Introduce random case variation."""
    return ''.join(random.choice([c.upper(), c.lower()]) for c in word)

def generate_error_word(reference_word):
    """Generate a misspelled version of a reference word."""
    error_type = random.choices(
        ['typo', 'phonetic', 'vowel', 'case'],
        weights=[0.3, 0.3, 0.2, 0.2], k=1
    )[0]
    
    if error_type == 'typo':
        return introduce_typo(reference_word)
    elif error_type == 'phonetic':
        return introduce_phonetic_error(reference_word)
    elif error_type == 'vowel':
        return introduce_phonetic_error(reference_word)  # Vowel stretching/reduction
    else:  # case
        return introduce_case_variation(reference_word)

def generate_error_words(reference_words, num_errors=10000):
    """Generate misspelled words from reference words."""
    error_words = []
    for _ in range(num_errors):
        ref_word = random.choice(reference_words)
        error_word = generate_error_word(ref_word)
        error_words.append(error_word)
    return error_words

def save_to_file(words, filename):
    """Save words to a file, one per line."""
    with open(filename, 'w', encoding='utf-8') as f:
        for word in words:
            f.write(word + '\n')

if __name__ == '__main__':
    # Generate reference words
    reference_words = generate_reference_words(5000)
    save_to_file(reference_words, 'reference.txt')
    
    # Generate error words
    error_words = generate_error_words(reference_words, 10000)
    save_to_file(error_words, 'errors.txt')
    
    print("Generated reference.txt with 5,000 words and errors.txt with 10,000 words.")