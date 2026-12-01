import re

# Keep sentiment-changing words such as not, no, never, very, but, and however.
NEGATION_WORDS = {'not', 'no', 'nor', 'never', 'none', 'cannot', 'cant', 'dont', 'doesnt', 'didnt', 'isnt', 'wasnt', 'wont', 'wouldnt', 'couldnt', 'shouldnt'}
BASIC_STOPWORDS = {'a','an','the','is','are','was','were','be','been','being','am','of','in','on','at','to','for','with','and','or','as','by','from','this','that','these','those','it','its','my','our','their','your','his','her'}

def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"[^a-z\s]", " ", text)
    words = text.split()
    words = [w for w in words if w not in BASIC_STOPWORDS or w in NEGATION_WORDS]
    return " ".join(words)
