#import urllib.request
import re
#url=("https://raw.githubusercontent.com/rasbt/"
     #"LLMs-from-scratch/main/ch02/01_main-chapter-code/"
     #"the-verdict.txt")
file_path="the-verdict.txt"
#urllib.request.urlretrieve(url,file_path)

with open("the-verdict.txt","r",encoding="utf-8") as f:
    raw_text=f.read()
print("The total number of character :", len(raw_text))
print(raw_text[:99])
# Now let us tokenize the short story into individual words and characters 
preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
preprocessed=[item.strip() for item in preprocessed if item.strip()]
print(len(preprocessed))
#print(preprocessed[:30])

#now let us create a vocabulary that defines how we map each unique to word(character) into a unique integer
#first let us check the size of our vocabulary before creating it 
all_words=sorted(set(preprocessed))
vocab_size=len(all_words)
print(vocab_size)

#after finding out the size of our vocabulary let us create the vocabulary and print the first 51 words(0-50)
vocab={token:integer for integer,token in enumerate(all_words)}
for i,item in enumerate(all_words):
    print(item)
    if i>=50:
        break

#Let us create a simple tokenizer that is able to convert string into integer using a simple encoder 
# We will also have a decoder which does the vice versa
class SimpleTokenizerV1:
    def __init__(self,vocab):
        self.str_to_int=vocab
        self.int_to_str={i:s for s,i in vocab.items()}

    def encode(self,text):
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        preprocessed=[item.strip() for item in preprocessed if item.strip()]
        ids=[self.str_to_int[s] for s in preprocessed]
        return ids

    def decode(self,ids):
        text="".join([self.int_to_str[i] for i in ids])
        text = re.sub(r'\s+([,.?!"()])', r'\1', text)
        return text

#Let us test Our SimpleTokenizerV1 using a small text from our verdict text
tokenizer=SimpleTokenizerV1(vocab)
text="""It was not till three years later that, in the course of a few weeks' idling on the Riviera, it suddenly occurred to me."""
ids=tokenizer.encode(text)
print(ids)
#now let us test our decoder
re_text=tokenizer.decode(ids)
print(re_text)
#When the tokenizer encounter a new word that is not in the vocabulary we get an error 
# we will add a special context tokens to solve this problem
all_tokens=sorted(list(set(preprocessed)))
all_tokens.extend(["<|endoftext|>","<|unk|>"])
vocab={token:integer for integer,token in enumerate(all_tokens)}
#The length will be 1132 compared to the initial 1130 because we have added two extra tokens
print(len(vocab))
#Let us print the last five enntries to check
for i,item in enumerate(list(vocab.items())[-5:]):
   print(item)

#Now let us build a tokenizer that is able to handle the unknowns workds

class SimpleTokenizerV2:
    def __init__(self,vocab):
        self.str_to_int=vocab
        self.int_to_str={i:s for s,i in vocab.items()}

    def encode(self,text):
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        preprocessed=[item.strip() for item in preprocessed if item.strip()]
        preprocessed=[item if item in self.str_to_int 
                      else "<|unk|>" for item in preprocessed]
        ids=[self.str_to_int[s] for s in preprocessed]
        return ids

    def decode(self,ids):
        text=" ".join([self.int_to_str[i] for i in ids])
        text = re.sub(r'\s+([,.?!"()])', r'\1', text)
        return text

text1="Hello, do you like tea?"
text2="I really like a certain girl."
text="<|endoftext|>".join((text1,text2))
print(text)
#Let us test our encode for our tokenizer SimpleTokenizerV2
tokenizer=SimpleTokenizerV2(vocab)
ids=tokenizer.encode(text)
print(ids)
#Now let us test oour decoder
print(tokenizer.decode(ids))