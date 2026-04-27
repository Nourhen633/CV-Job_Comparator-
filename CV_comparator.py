"""This project compares a CV with a job description by extracting predefined technical and soft‑skill keywords.  
It supports PDF, TXT, DOCX, and URL-based job descriptions.  
The program loads both files, extracts keywords, finds common ones, and prints how well the CV matches the job."""
import requests
from PyPDF2 import PdfReader
from docx import Document
import os
"""Handles all file-related operations:
    - Downloading files from URLs
    - Reading PDF, TXT, DOCX files
    - Detecting file type
    - Opening files and returning text content
    """
class Ressources:
    """ Downloads a file from a URL and saves it locally
        Raises:
            ValueError: if filename is empty
            FileNotFoundError: if URL is invalid
            IOError: if file cannot be saved """
    @staticmethod  
    def downloadFile(url, fileName):
        response = requests.get(url)
        if fileName=="" or fileName==None:
            raise ValueError("you must enter a valid file name")
            
        #we try to download the file
        try:
            response.raise_for_status()
        except Exception as e:
            raise FileNotFoundError(f"Could not download file from URL: {url}. Error: {e}")
        #we try to save it
        try:
            with open(fileName, "wb") as f:
                f.write(response.content)
        except Exception as e:
            raise IOError(f"Could not save file '{fileName}'. Error: {e}")
           
    #this function opens the needed file(the already downloaded file)
    def readURL(fileName):
        with open(fileName,"rb") as f:
            return f.read()
        
    #read the file if it is in pdf form 
    def readPdf(file_path):
        reader = PdfReader(file_path)
        text = ""
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text
        return text
    
    #read the file if it is in txt form  
    def read_txt(path):
        with open(path,"r", encoding="utf-8") as f:
            return f.read()
        
    #read the file if it is in docx form 
    def readDocx( file_path):
        doc = Document(file_path)
        text = "\n".join([para.text for para in doc.paragraphs])
        return text
    
    #this method detects the type of the file 
    def fileType(file_path):
        #the extension of the file 
        ext = os.path.splitext(file_path)[1].lower()
        if file_path.startswith("http://") or file_path.startswith("https://"):
            type="URL"
        elif ext==".pdf":
            type="PDF" 
        elif ext==".txt":
            type="TXT"
        elif ext==".docx":
            type="DOCX"
        else:
            #if the file hasn´t one of these forms : raise an exception 
            raise Exception("the type of file must be one of these: URL, PDF, Docx, txt")       
        return type

    # this method will decide wich method to use dependant from its type 
    def openFile(file_path, fileName):
        type=Ressources.fileType(file_path)
        if type=="URL":
            Ressources.downloadFile(file_path,fileName)
            data=Ressources.readURL(fileName)
            #the url returns bytes so we need to decode bytes into a text 
            return data.decode("utf-8", errors="ignore")
        elif type=="PDF":
            return Ressources.readPdf(file_path)
        elif type=="TXT":
            return Ressources.read_txt(file_path)
        elif type=="DOCX":
            return Ressources.readDocx(file_path)
        else:
            pass

#this class extracts keywords from text and compares CV with job description
class Analyser:
    #set of keywords to detect 
    KEYWORDS = {
        # Programming Languages
        "python", "java", "c", "c++", "c#", "javascript", "typescript",
        "go", "rust", "ruby", "php", "sql", "r", "matlab", "kotlin", "swift",

        # Cloud & DevOps
        "aws", "azure", "google cloud", "docker", "kubernetes", "terraform",
        "ansible", "jenkins", "gitlab ci", "github actions", "linux", "bash",
        "ci/cd", "openshift",

        # AI & Machine Learning
        "machine learning", "deep learning", "neural networks", "tensorflow",
        "pytorch", "scikit-learn", "pandas", "numpy", "opencv", "nlp",
        "computer vision", "reinforcement learning", "llm", "huggingface",

        # Data Engineering & Databases
        "nosql", "mongodb", "postgresql", "mysql", "redis", "elasticsearch",
        "snowflake", "bigquery", "spark", "hadoop", "kafka", "etl",

        # Testing & Quality
        "unit testing", "integration testing", "selenium", "junit", "pytest",
        "test automation", "quality assurance",

        # Tools & Frameworks
        "git", "github", "gitlab", "vs code", "intellij", "react", "node.js",
        "django", "flask", "spring boot", "fastapi",

        # Cybersecurity
        "penetration testing", "vulnerability assessment", "owasp", "nmap",
        "burp suite", "metasploit", "siem", "ids", "ips", "network security",
        "encryption", "threat modeling",

        # Soft Skills
        "teamwork", "communication", "problem-solving", "leadership",
        "time management", "critical thinking"
    }
    #the method extractor_of_words transforms a given text into a list  
    def extractor_of_keywords (text):
        text=text+" "    
        listOfKeywords=[]
        start=0
        for j,i in enumerate (text):
            if i in [" ",".",",",";"]:
                word=text[start:j]
                start=j+1
                lowerWord= word.lower()
                if lowerWord in Analyser.KEYWORDS and not lowerWord in listOfKeywords:
                    listOfKeywords.append(lowerWord)        
        return listOfKeywords  
    #print(extractor_of_keywords("if GO sqL python."))   

    def comparator(job,cv):
        kj=Analyser.extractor_of_keywords(job)
        kcv=Analyser.extractor_of_keywords(cv)
        #calculation of common keywords
        """common_keywords=[]
        for i in kj:
            for j in kcv:
                if i==j and not i in common_keywords:
                    common_keywords.append(i)
        this block could be replaced with:(O(n^2))            """
        common_keywords=list(set(kj)&set(kcv))
        # gives the user a rate of how far is his CV matched with the Job´s describtion and give him some advices to make his chances higher             
        try:
            cvStrength= (len(common_keywords)/len(kj))*100
        except ZeroDivisionError :
            print("the job describtion has none of the keywords")    
        else:    
            if cvStrength<=25:
                print (f"weak CV for this Job, try to use words like these {kj}")
            elif cvStrength<=50:
                print (f"correspondant CV for this Job, try to use more words like these {kj}")
            else: 
                print ("perfect CV for this job")    