from nltk.stem import SnowballStemmer

from nltk import RegexpTokenizer, LancasterStemmer, PorterStemmer

filename = 'data/text_run_eng.txt'
with open(filename,'r') as reader:
    input_raw_text = reader.read()
    print('raw text is: {}'.format(input_raw_text))

custom_tokenizer = RegexpTokenizer('\w+')
word_list = custom_tokenizer.tokenize(input_raw_text)

stemmer_sb = SnowballStemmer('english')
stemmer_lancaster = LancasterStemmer()
stemmer_porter = PorterStemmer()

print('Stemming {} words with 3 stemmer'.format(len(word_list)))

for word in word_list:
    print('{0}: {1}, {2}, {3}'.format(word,
                                      stemmer_sb.stem(word),
                                      stemmer_lancaster.stem(word),
                                      stemmer_porter.stem(word)))



