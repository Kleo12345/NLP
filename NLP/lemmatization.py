from nltk import WordNetLemmatizer, SnowballStemmer

import nltk
nltk.download('wordnet')
x='is'
y='was'

#print(x==y)
lemmatizer = WordNetLemmatizer()
sb = SnowballStemmer('english')
lemma1 = lemmatizer.lemmatize(x,'n')
print(lemma1)
lemma2 = lemmatizer.lemmatize(y,'v')
print(lemma2)

lemma3 = lemmatizer.lemmatize('go','n')
print(lemma1)
lemma4 = lemmatizer.lemmatize('went','v')
stemmer = sb.stem('went')
print(f'lemma: {lemma4} VS stemming: {stemmer}')