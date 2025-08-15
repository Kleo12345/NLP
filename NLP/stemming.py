from nltk.stem import SnowballStemmer
stemmer = SnowballStemmer('italian')
eg_list = []
eg = ['corriamo','corrono','correte','correvano']
eg2 = ['bambino','bambine','bambini','bambina']

eg_list.extend(eg)
eg_list.extend(eg2)

print('words: {}\n'.format(eg_list))

for word in eg_list:
    print(' - {}'.format(stemmer.stem(word)))