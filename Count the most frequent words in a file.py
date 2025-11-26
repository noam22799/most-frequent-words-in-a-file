#Import moudle string and sys
import string
import sys

#Read file content and turn the words in the file into a list
def file_content_to_list(file_name):
    with open(file_name,'r') as file:
        text=file.read()
    for p in string.punctuation:
         text=text.replace(p,"")
    list_content=text.split()
    return list_content

#creating a dictionary that contains for each word in the file how many time it showed
def count_word_dictionary(list_content):
      count_word=dict()
      for word in list_content:
           if word in count_word:
                count_word[word]+=1
           else:
                count_word[word]=1
      return count_word

#create a list that is arranged from the most common word to the leastest
def ordered_list(count_word):
     ordered_list=sorted(count_word.items(), key=lambda x: x[1], reverse=True)
     return ordered_list

#Prints first N(number that we get from the user) words in the orderd list
def Prints_n_words(file_name,commonN):
     list_content=file_content_to_list(file_name)
     count_word=count_word_dictionary(list_content)
     orderd_lst=ordered_list(count_word)
     for item in range(commonN):
        word, count = orderd_lst[item]
        print(f"word {word} {count} times")

#main function
def main(file_name,commonN):
    Prints_n_words(file_name,commonN)

if __name__ == "__main__":
    if len(sys.argv) == 3:
        file_name = sys.argv[1]
        print(sys.argv)
        try:
            commonN = int(sys.argv[2]) 
            if commonN > 0:
                main(file_name,commonN)
            else:
                print("commonN must be higher than 0. ")
        except  ValueError:
            print("Error commonN must be an interger. ")
    else:
        print("Error, enter 2 arguments in the command line.")