from CV_comparator import Ressources, Analyser
""" Asks the user for a file path .
    If URL: asks for a filename and retries on error.
    Returns the text content of the file """
def executer(inputFile):
    path= input(f"enter the path of the {inputFile}")
    if Ressources.fileType(path)=="URL":
        while True:
            try:
                name=input(f"choose a name for the {inputFile}") 
                r=Ressources.openFile(path,name)
                return r
            except Exception as e:
                print(f"there is an error:{e}")      
                print("try again")   
    else:
        name=None
        return Ressources.openFile(path,name)

#loads the both files and compares them   
def main():    
    cv=executer(inputFile="CV")
    job=executer(inputFile="Job")
    result= Analyser.comparator(job,cv)
    print(result) 

main()