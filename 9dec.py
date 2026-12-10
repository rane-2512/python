#Q2. Hospital Patient Management System (Moderate – 7 Marks)
#Create a Python program to manage patient registration and consultation using m
#1.Create a class named Patient with:
#Patient ID
#Patient Name
#Disease Name
#Create two threads:
#Registration Thread
#The Registration Thread should display patient details.
#The Consultation Thread should display consultation status.
#Handle the following exceptions:
#Patient ID should be numeric.
#Patient Name should not be empty.
#Disease Name should not be empty.
import threading
class Patient:
    def __init__(self, patient_id, patient_name, disease_name):
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.disease_name = disease_name
    def register(self):
        print("\n----- Patient Registration -----")
        print("Patient ID:", self.patient_id)
        print("Patient Name:", self.patient_name)
        print("Disease Name:", self.disease_name)
        print("Patient Registered Successfully!")
    def consult(self):
        print("\n----- Patient Consultation -----")
        print("Patient:", self.patient_name)
        print("Disease:", self.disease_name)
        print("Consultation is in Progress...")
        print("Consultation got completed....")
try:
     pid =input("Enter Patient ID: ")
     if not pid.isdigit():
        raise ValueError("Patient ID should be valid")
    
     name = input("Enter Patient Name: ")
     if name.isdigit():
         raise ValueError("enter characters")
     if not name.isalpha():
         raise ValueError("should be characters")
    
    
     disease = input("Enter Disease Name: ")
     p = Patient(pid, name, disease)
     t1 = threading.Thread(target=p.register)
     t2 = threading.Thread(target=p.consult)
     t1.start()
     t2.start()
     t1.join()
     t2.join()
except ValueError as e:
    print("Error:", e)
except Exception as e:
    print("Unexpected Error:", e)
