# In this file we will be downloading the data that will be used at the beginning for creating the vocabulary,
#It is small and we will therefore be required to come up with a way of adding more words to our vocabulary
import urllib.request
url=("https://raw.githubusercontent.com/rasbt/"
     "LLMs-from-scratch/main/ch02/01_main-chapter-code/"
     "the-verdict.txt")
file_path="the-verdict.txt"
urllib.request.urlretrieve(url,file_path)

with open("the-verdict.txt","r",encoding="utf-8") as f:
    raw_text=f.read()
print("The total number of character :", len(raw_text))
print(raw_text[:99])