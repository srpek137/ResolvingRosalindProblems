#Creating a fuction to read the variables and Resolve the GC Content problem
def computeGC(key, newDna , dict , count ):
    for i in range (len(dnaString)):
        if (dnaString[i] == ">"):
            key = dnaString[i + 1: i + 14]
            newDna = ""
            count = 0

        elif (dnaString[i] in ['A' , 'C' ,'T' , 'G']):
            if(dnaString[i] in ['C' , 'G' ]):
                count += 1
            newDna = newDna + dnaString[i]
            dict[key] = [(count/len(newDna) * 100), newDna]

    return dict

#Creating variables
#file = open('','r')
#dnaString = file.read().rstrip()
dnaString = "ACTGGGCATCGGGGATCGGTTTAACGACTG"
key = ""
newDna = ""
dict = {}
count = 0

dict = computeGC(key,newDna,dict,count)

finalVal = (max(zip(dict.values(),dict.keys())))

#Showing the Results
print(finalVal[1])
print(finalVal[0][0])