import nltk
from nltk import WordNetLemmatizer
from utility import map_postag_into_wordnet

#nltk.download('punkt_tab')
#nltk.download('averaged_perceptron_tagger_eng')
sentence = 'vegetables are type of economic plants'

sentence_tokens = nltk.word_tokenize(sentence.lower())
print(sentence_tokens)

pos_tags = nltk.pos_tag(sentence_tokens)
print(pos_tags)

lemmatizer = WordNetLemmatizer()
sentence_lemmas = []
for token,pos_tag in zip(sentence_tokens,pos_tags):
    lemma1 = lemmatizer.lemmatize(token,map_postag_into_wordnet(pos_tag[1]))
    print(f'word: {token} - pos_tag: {pos_tag[1]} - pos: {map_postag_into_wordnet(pos_tag[1])} - lemma: {lemma1}')
    sentence_lemmas.append(lemma1)

print(sentence_lemmas)

