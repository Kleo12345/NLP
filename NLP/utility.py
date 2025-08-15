from nltk.corpus import wordnet

def map_postag_into_wordnet(postag):
    # input: value from pos_tag
    # output: value for WordNet lemmatizer
    # mapping logic:
    # pos_tags that begin with J are adjectives
    # with V are verbs
    # with N are nouns
    # with R are adverbs
    #
    # Create a dictionary with the mapping:
    tag_map = {"j": wordnet.ADJ,
    "n": wordnet.NOUN,
    "v": wordnet.VERB,
    "r": wordnet.ADV}
    # Create a default option, to be used when the mapping fails:
    default_pos = wordnet.NOUN
    # Now return the value for the appropriate key (key = 1st letter of the postag)
    # if the key is not found, return the chosen default
    wordnet_tag = tag_map.get(postag[0].lower(), default_pos)
    return wordnet_tag


# TEST for map_postag_into_wordnet function:
# test_pos_tag = ['JJ', 'NNS', 'VBN', 'RBR', 'missing_tag']
# print('\nTest for the mapping function:')
# for input_tag in test_pos_tag:
#     mapped_tag = map_postag_into_wordnet(input_tag)
#     print('\tInput tag \'{}\' is mapped into \'{}\''.format(input_tag, mapped_tag))

