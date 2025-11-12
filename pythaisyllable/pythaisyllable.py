# https://github.com/PyThaiNLP/thai-syllables-cut/tree/master

from pythainlp.tokenize import word_tokenize
from pythainlp.util import Trie
import os, codecs

fileDir = os.path.dirname(__file__)
filename = os.path.join(fileDir, "data.txt")
filename2 = os.path.join(fileDir, "word_not_syllables_cut.txt")

def get_data(file):
    with codecs.open(file, "r", encoding="utf8") as f:
        lines = f.read().splitlines()
    return lines

# โหลดคำใน dict แล้วสร้าง Trie เพียงครั้งเดียว
custom_dict_words = get_data(filename) + get_data(filename2)
custom_trie = Trie(custom_dict_words)

def segment(txt):
    return word_tokenize(txt, engine="newmm", custom_dict=custom_trie, keep_whitespace=False)

def segment_sentence(data):
    list1 = word_tokenize(data, engine="newmm", keep_whitespace=False)
    list2 = []
    for chunk in list1:
        list2.extend(segment(chunk))
    return list2

if __name__ == "__main__":
    s = "รามเกียรติ์เป็นวรรณคดีเพชรน้ำหนึ่งแห่งวรรณกรรมไทย"
    # s = "สบายดี"
    seg = segment(s)
    print(seg)
    print(len(seg))