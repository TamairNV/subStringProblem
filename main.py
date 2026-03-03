import random


import time;


def getRandomBases(length = 400):
    return "".join(random.choices("ATCG", k=length))



def getSet(st,size = 4):
    hashSet = set()
    indexSet = {}
    for i in range(len(st)-size+1):
        sliceString = st[i:i+size]
        hashSet.add(sliceString)
        indexSetPoint = indexSet.get(sliceString,[])
    
        indexSetPoint.append(i)
        indexSet[sliceString] = indexSetPoint

    return [hashSet,indexSet,st]








def extendMatches(fullSet1,fullSet2,length = 4):

    baseMatches = fullSet1[0].intersection(fullSet2[0])
    matches = {}

    for m in baseMatches:
        for i in range(len(fullSet1[1][m])):
            for j in range(len(fullSet2[1][m])):
                index1 = fullSet1[1][m][i]+length
                index2 = fullSet2[1][m][j]+length
                
                
                matching = True
                while(matching):
                    
                    if (index1 >= len(fullSet1[2]) or index2 >= len(fullSet2[2])) or fullSet1[2][index1] != fullSet2[2][index2]:

                        currentEndPos = matches.get(index1-1,-1)
                        if currentEndPos == -1 or (  index1-1-currentEndPos["indexs"][0]) < (index1-1 - fullSet1[1][m][i]):
                                matches[index1-1] =                     {
                                "match" : fullSet1[2][ fullSet1[1][m][i]:index1-1],
                                "indexs" : [fullSet1[1][m][i],index1-1]
                            }
                        
                            
            
                        matching = False
                    else:
                        index1 +=1
                        index2 +=1



    return matches


def findMatches(str1,str2,kmer):
    set1 = getSet(str1, size = kmer)
    set2 = getSet(str2, size = kmer)

    print("Created Sets")
    matches = extendMatches(set1,set2,length = kmer)

    return matches


kmer = 32
baseSize = 100000000
string1 = getRandomBases(length=baseSize)
string2 =getRandomBases(length=baseSize)
print("Created Random Bases")
startTime = time.time()
matches = findMatches(string1,string2,kmer)
endTime = time.time()


from operator import itemgetter


largest = [0,""]
plainMatches = []
for match in map(itemgetter("match"), matches.values()):
    l = len(match)
    if l > largest[0]:
        largest = [l,match]
    plainMatches.append(match)

print(plainMatches)

print("\n")
print(f"Matching substring min length {kmer} with string length {len(string1)}")
print(f"The largest match was {largest[0]}: {largest[1]}")
print(f"There where {len(plainMatches)} matches")

print(f"Took {endTime - startTime}")










