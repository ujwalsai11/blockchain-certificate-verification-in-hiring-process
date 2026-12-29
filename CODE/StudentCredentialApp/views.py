from django.shortcuts import render
from django.template import RequestContext
from django.contrib import messages
from django.http import HttpResponse
from django.conf import settings
import os
import json
from web3 import Web3, HTTPProvider
import hashlib
import os
from django.core.files.storage import FileSystemStorage
import pickle

global details, username, school_name, company_name
details=''
global contract
one={
    'from':'0x76cb37253809d7ee82BA1D315bBd1fe1a41bd67b'##account address
}

def readDetails(contract_type):
    global details
    details = ""
    print(contract_type+"======================")
    blockchain_address = 'http://127.0.0.1:7545' #Blokchain connection IP
    web3 = Web3(HTTPProvider(blockchain_address))
    # web3.eth.defaultAccount = web3.eth.accounts[0]
    compiled_contract_path = 'Student.json' #student contract code
    deployed_contract_address = '0xb3A6c0aA598C80b96786545E12AE812677069D9F' #hash address to access student contract address
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    file.close()
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi) #now calling contract to access data
    if contract_type == 'schoolcompany':
        details = contract.functions.getUniversityCompany().call(one)
    if contract_type == 'enrollstudent':
        details = contract.functions.getStudent().call(one)
    if contract_type == 'credential':
        details = contract.functions.getCredential().call(one)
    if contract_type == 'accessrequest':
        details = contract.functions.getAccess().call(one)
    print(details)    

def saveDataBlockChain(currentData, contract_type):
    global details
    global contract
    details = ""
    blockchain_address = 'http://127.0.0.1:7545'
    web3 = Web3(HTTPProvider(blockchain_address))
    # web3.eth.defaultAccount = web3.eth.accounts[0]
    compiled_contract_path = 'Student.json' #student contract file
    deployed_contract_address = '0xb3A6c0aA598C80b96786545E12AE812677069D9F' #contract address
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    file.close()
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    readDetails(contract_type)
    if contract_type == 'schoolcompany':
        details+=currentData
        msg = contract.functions.addUniversityCompany(details).transact(one)

    if contract_type == 'enrollstudent':
        details+=currentData
        msg = contract.functions.enrollStudent(details).transact(one)

    if contract_type == 'credential':
        details+=currentData
        msg = contract.functions.setCredentialData(details).transact(one)
    
    if contract_type == 'accessrequest':
        details+=currentData
        msg = contract.functions.setAccessRequest(details).transact(one)


def saveDataBlockChain1(currentData, contract_type):
    global details
    global contract
    details = ""
    blockchain_address = 'http://127.0.0.1:7545'
    web3 = Web3(HTTPProvider(blockchain_address))
    # web3.eth.defaultAccount = web3.eth.accounts[0]
    compiled_contract_path = 'Student.json' #student contract file
    deployed_contract_address = '0xb3A6c0aA598C80b96786545E12AE812677069D9F' #contract address
    with open(compiled_contract_path) as file:
        contract_json = json.load(file)  # load contract info as JSON
        contract_abi = contract_json['abi']  # fetch contract's abi - necessary to call its functions
    file.close()
    contract = web3.eth.contract(address=deployed_contract_address, abi=contract_abi)
    if contract_type == 'credential':
        msg = contract.functions.setCredentialData(currentData).transact(one)
    
    

def StudentLoginAction(request):
    if request.method == 'POST':
        global details, username
        username = request.POST.get('username', False)
        readDetails('enrollstudent')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[1] == username:
                status = "success"
                break
        if status == "success":
            context= {'data':'Welcome '+username}
            return render(request, "StudentScreen.html", context)
        else:
            context= {'data':'Invalid username'}
            return render(request, 'StudentLogin.html', context)            

def CompanyLoginAction(request):
    if request.method == 'POST':
        global details, username, school_name, company_name
        username = request.POST.get('username', False)
        password = request.POST.get('password', False)
        readDetails('schoolcompany')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[0] == 'company' and array[4] == username and array[5] == password:
                status = "success"
                company_name = array[1]
                break
        if status == "success":
            context= {'data':'Welcome '+username}
            return render(request, "CompanyScreen.html", context)
        else:
            context= {'data':'Invalid username'}
            return render(request, 'CompanyLogin.html', context)

def UniversityLoginAction(request):
    if request.method == 'POST':
        global details, username, school_name, company_name
        username = request.POST.get('username', False)
        password = request.POST.get('password', False)
        readDetails('schoolcompany')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            print(array)
            if array[0] == 'university' and array[4] == username and array[5] == password:
                status = "success"
                school_name = array[1]
                break
        if status == "success":
            context= {'data':'Welcome '+username}
            return render(request, "UniversityScreen.html", context)
        else:
            context= {'data':'Invalid username'}
            return render(request, 'UniversityLogin.html', context)

def UploadCertificate(request):
    if request.method == 'GET':
       return render(request, 'UploadCertificate.html', {})

def UpdateCertificate(request):
    if request.method == 'GET':
       return render(request, 'UpdateCertificate.html', {})    

def index(request):
    if request.method == 'GET':
       return render(request, 'index.html', {})

def EnrollStudent(request):
    if request.method == 'GET':
       return render(request, 'EnrollStudent.html', {})    

def UniversityLogin(request):
    if request.method == 'GET':
       return render(request, 'UniversityLogin.html', {})

def CompanyLogin(request):
    if request.method == 'GET':
       return render(request, 'CompanyLogin.html', {})    

def StudentLogin(request):
    if request.method == 'GET':
       return render(request, 'StudentLogin.html', {})

def UniversitySignup(request):
    if request.method == 'GET':
       return render(request, 'UniversitySignup.html', {})

def CompanySignup(request):
    if request.method == 'GET':
       return render(request, 'CompanySignup.html', {})

def UniversitySignupAction(request):
    if request.method == 'POST':
        global details
        school = request.POST.get('t1', False)
        address = request.POST.get('t2', False)
        contact = request.POST.get('t3', False)
        user = request.POST.get('t4', False)
        password = request.POST.get('t5', False)
        readDetails('schoolcompany')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[4] == user:
                status = user+" Username already exists"
                break
        if status == "none":
            data = "university#"+school+"#"+address+"#"+contact+"#"+user+"#"+password+"\n"
            saveDataBlockChain(data,"schoolcompany")
            context = {"data":"University signup task completed"}
            return render(request, 'UniversitySignup.html', context)
        else:
            context = {"data":status}
            return render(request, 'UniversitySignup.html', context)
                               
def CompanySignupAction(request):
    if request.method == 'POST':
        global details
        company = request.POST.get('t1', False)
        address = request.POST.get('t2', False)
        contact = request.POST.get('t3', False)
        user = request.POST.get('t4', False)
        password = request.POST.get('t5', False)
        readDetails('schoolcompany')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[4] == user:
                status = user+" Username already exists"
                break
        if status == "none":
            data = "company#"+company+"#"+address+"#"+contact+"#"+user+"#"+password+"\n"
            saveDataBlockChain(data,"schoolcompany")
            context = {"data":"Company signup task completed"}
            return render(request, 'CompanySignup.html', context)
        else:
            context = {"data":status}
            return render(request, 'CompanySignup.html', context)            
                
def ViewStudents(request):
    if request.method == 'GET':
        global details, username, school_name
        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="" >'
        arr = ['University Name','Student ID','Student Name','University Details','Course Name','Joining Date']
        output += "<tr>"
        for i in range(len(arr)):
            output += "<th>"+font+arr[i]+"</th>"
        readDetails('enrollstudent')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            print(arr[i])
            array = arr[i].split("#")
            output += "<tr><td>"+font+array[0]+"</td>"
            output += "<td>"+font+array[1]+"</td>"
            output += "<td>"+font+array[2]+"</td>"
            output += "<td>"+font+array[3]+"</td>"
            output += "<td>"+font+array[4]+"</td>"
            output += "<td>"+font+array[5]+"</td>"
        context= {'data':output}        
        return render(request, 'ViewStudents.html', context)            
        
# def EnrollStudentAction(request):
#     if request.method == 'POST':
#         global details, username, school_name
#         sid = request.POST.get('t1', False)
#         sname = request.POST.get('t2', False)
#         school_details = request.POST.get('t3', False)
#         course = request.POST.get('t4', False)
#         joining_date = request.POST.get('t5', False)
#         readDetails('enrollstudent')
#         arr = details.split("\n")
#         status = "none"
#         for i in range(len(arr)-1):
#             array = arr[i].split("#")
#             if array[0] == sid:
#                 status = sid+" Student ID already exists"
#                 break
#         if status == "none":
#             details = ""
#             data = school_name+"#"+sid+"#"+sname+"#"+school_details+"#"+course+"#"+joining_date+"\n"
#             saveDataBlockChain(data,"enrollstudent")
#             context = {"data":"New Student Enrollment Task Completed"}
#             return render(request, 'EnrollStudent.html', context)
#         else:
#             context = {"data":status}
#             return render(request, 'EnrollStudent.html', context)


def EnrollStudentAction(request):
    if request.method == 'POST':
        global details, username, school_name
        sid = request.POST.get('t1', '').strip()
        sname = request.POST.get('t2', '').strip()
        school_details = request.POST.get('t3', '').strip()
        course = request.POST.get('t4', '').strip()
        joining_date = request.POST.get('t5', '').strip()
        
        # Read the existing student details
        readDetails('enrollstudent')
        
        # Split the details into an array of student data
        arr = details.split("\n")
        status = "none"
        
        # Check if the student ID already exists
        for i in range(len(arr) - 1):  # Avoid checking the last empty line
            if arr[i].strip():  # Check if line is not empty
                array = arr[i].split("#")
                if len(array) >= 2 and array[1].strip() == sid:  # Assuming ID is at index 1
                    status = f"Student ID {sid} already exists! Cannot enroll duplicate ID."
                    break
        
        if status == "none":
            # Clear the details to prepare for new data
            details = ""
            
            # Format the new student data
            data = school_name + "#" + sid + "#" + sname + "#" + school_details + "#" + course + "#" + joining_date + "\n"
            
            # Save the new student data
            saveDataBlockChain(data, "enrollstudent")
            
            context = {"data": f"Student {sname} (ID: {sid}) enrolled successfully!"}
            return render(request, 'EnrollStudent.html', context)
        else:
            # If the ID already exists, prevent enrollment and show an error message
            context = {"data": status}
            return render(request, 'EnrollStudent.html', context)


def UploadCertificateAction(request):
    if request.method == 'POST':
        global details, username, school_name
        sid = request.POST.get('t1', False)
        certificate = request.POST.get('t2', False)
        issue_date = request.POST.get('t3', False)
        filename = request.FILES['t4'].name
        myfile = request.FILES['t4'].read()
        
        # Read existing credentials
        readDetails('credential')
        credential = details.split("\n")
        
        # Calculate hash of the new certificate
        result = hashlib.sha256(myfile)
        new_hashcode = result.hexdigest()
        
        # Dictionary to store existing certificates
        existing_certificates = {}
        duplicate_found = False
        duplicate_message = ""
        
        # Parse existing certificates
        for i in range(len(credential) - 1):
            if credential[i].strip():
                array = credential[i].split("#")
                if len(array) >= 7:
                    existing_cert_id = array[1].strip()
                    existing_student_id = array[2].strip()
                    existing_cert_name = array[3].strip()
                    existing_hash = array[6].strip()
                    
                    # Store for duplicate checking
                    key = existing_hash  # Use hash as unique key
                    existing_certificates[key] = {
                        'student_id': existing_student_id,
                        'cert_name': existing_cert_name,
                        'cert_id': existing_cert_id
                    }
        
        # Check for duplicates
        if new_hashcode in existing_certificates:
            duplicate_found = True
            duplicate_message = f"❌ DUPLICATE CERTIFICATE DETECTED!\nThis exact certificate was already issued to Student ID: {existing_certificates[new_hashcode]['student_id']}\nCertificate ID: {existing_certificates[new_hashcode]['cert_id']}\nCertificate Name: {existing_certificates[new_hashcode]['cert_name']}"
        
        # Optional: Check if same student is getting duplicate certificate name
        for existing in existing_certificates.values():
            if existing['student_id'] == sid and existing['cert_name'] == certificate:
                duplicate_found = True
                duplicate_message = f"❌ Student {sid} already has certificate '{certificate}'! Duplicate not allowed."
                break
        
        if duplicate_found:
            context = {"data": duplicate_message}
            return render(request, 'UploadCertificate.html', context)
        
        # No duplicate found, proceed with upload
        certificate_id = len(credential)
        
        # Save certificate file
        file_path = f'StudentCredentialApp/static/certificates/{certificate_id}.png'
        with open(file_path, "wb") as file:
            file.write(myfile)
        
        # Save to blockchain
        data = f"{school_name}#{certificate_id}#{sid}#{certificate}#{issue_date}#{filename}#{new_hashcode}\n"
        saveDataBlockChain(data, "credential")
        
        success_message = f"✅ Certificate uploaded successfully!\nCertificate ID: {certificate_id}\nHash: {new_hashcode[:20]}...\nStudent: {sid}"
        context = {"data": success_message}
        return render(request, 'UploadCertificate.html', context)

# def UploadCertificateAction(request):
#     if request.method == 'POST':
#         global details, username, school_name
#         sid = request.POST.get('t1', False)
#         certificate = request.POST.get('t2', False)
#         issue_date = request.POST.get('t3', False)
#         filename = request.FILES['t4'].name
#         myfile = request.FILES['t4'].read()
#         '''
#         myfile = pickle.dumps(myfile)
#         hashcode = api.add_pyobj(myfile)
#         #readDetails('credential')
#         '''
#         readDetails('credential')
#         credential = details.split("\n")
#         certificate_id = len(credential)
#         #if certificate_id > 1:
#         #certificate_id = certificate_id + 1 
#         result = hashlib.sha256(myfile)
#         hashcode = result.hexdigest()
#         with open('StudentCredentialApp/static/certificates/'+str(certificate_id)+".png", "wb") as file:
#             file.write(myfile)
#         file.close()    
#         data = school_name+"#"+str(certificate_id)+"#"+sid+"#"+certificate+"#"+issue_date+"#"+filename+"#"+hashcode+"\n"
#         saveDataBlockChain(data,"credential")
#         context = {"data":"Certificate saved with hashcode saving in Blockchain: "+hashcode}
#         return render(request, 'UploadCertificate.html', context)

def UpdateCertificateAction(request):
    if request.method == 'POST':
        global details, username, school_name
        cid = request.POST.get('certificate', False)
        sid = request.POST.get('t1', False)
        certificate = request.POST.get('t2', False)
        issue_date = request.POST.get('t3', False)
        filename = request.FILES['t4'].name
        myfile = request.FILES['t4'].read()
        result = hashlib.sha256(myfile)
        hashcode = result.hexdigest()
        if os.path.exists('StudentCredentialApp/static/certificates/'+cid+".png"):
            os.remove('StudentCredentialApp/static/certificates/'+cid+".png")
        with open('StudentCredentialApp/static/certificates/update'+cid+".png", "wb") as file:
            file.write(myfile)
        file.close()    
        '''
        myfile = pickle.dumps(myfile)
        hashcode = api.add_pyobj(myfile)
        '''
        readDetails('credential')
        data = ""
        credential = details.split("\n")
        flag = False
        output = "Given Certificate or Student Id doesn't match"
        for i in range(len(credential)-1):
            array = credential[i].split("#")
            if array[1] != cid:
                data += credential[i]+"\n"
            if array[1] == cid:
                flag = True
        if flag == True:

            data += school_name+"#"+"update"+cid+"#"+sid+"#"+certificate+"#"+issue_date+"#"+filename+"#"+hashcode+"\n"
            saveDataBlockChain1(data,"credential")
            output = "Modified certificate saved with hashcode saving in Blockchain: "+hashcode
        context = {"data":output}
        return render(request, 'UpdateCertificate.html', context)    
    

def SendAccessRequest(request):
    if request.method == 'GET':
        global details, username, school_name
        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="" >'
        arr = ['School Name','Student ID','Student Name','School Details','Course Name','Joining Date','Send Access Request']
        output += "<tr>"
        for i in range(len(arr)):
            output += "<th>"+font+arr[i]+"</th>"
        readDetails('enrollstudent')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            output += "<tr><td>"+font+array[0]+"</td>"
            output += "<td>"+font+array[1]+"</td>"
            output += "<td>"+font+array[2]+"</td>"
            output += "<td>"+font+array[3]+"</td>"
            output += "<td>"+font+array[4]+"</td>"
            output += "<td>"+font+array[5]+"</td>"
            output += '<td style="background-color: #f8f9fa; text-align: center;"><a href="SendRequest?t1=' + array[1] + '" style="font-size: 1.2rem; color: white; background-color: #3445db; padding: 8px 12px; border-radius: 5px; text-decoration: none; transition: background-color 0.3s ease;">Click Here</a></td></tr>'        
            context= {'data':output}        
        return render(request, 'SendAccessRequest.html', context) 

def SendRequest(request):
    if request.method == 'GET':
        global details, username, company_name
        sid = request.GET.get('t1', False)
        data = sid+"#"+company_name+"#Pending\n"
        saveDataBlockChain(data,"accessrequest")
        context = {"data":"Access Request sent to student: "+sid}
        return render(request, 'SendAccessRequest.html', context)

def checkAccess(credential_arr, sid):
    status = False
    for i in range(len(credential_arr)-1):
        arr = credential_arr[i].split("#")
        if arr[0] == sid and arr[1] == company_name and arr[2] == "Accepted":
            status = True
            break
    return status    

def AccessCertificate(request):
    if request.method == 'GET':
        global details, username, company_name
        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="" >'
        arr = ['University Name','Certificate ID', 'Student ID','Certificate Details','Issue Date','File Name','Hashcode','Certificate']
        output += "<tr>"
        for i in range(len(arr)):
            output += "<th>"+font+arr[i]+"</th>"
        readDetails('accessrequest')
        credential_arr = details.split("\n")
        readDetails('credential')
        access_certificate = details.split("\n")
        for i in range(len(access_certificate)-1):
            array = access_certificate[i].split("#")
            status = checkAccess(credential_arr, array[2])
            if status == True:
                output += "<tr><td>"+font+array[0]+"</td>"
                output += "<td>"+font+array[1]+"</td>"
                output += "<td>"+font+array[2]+"</td>"
                output += "<td>"+font+array[3]+"</td>"
                output += "<td>"+font+array[4]+"</td>"
                output += "<td>"+font+array[5]+"</td>"
                output += "<td>"+font+array[6]+"</td>"
                '''
                content = api.get_pyobj(array[5])
                content = pickle.loads(content)
                '''
                output+='<td><img src=static/certificates/'+array[1]+'.png  width=400 height=400></img></td>'    
        context= {'data':output}        
        return render(request, 'AccessCertificate.html', context) 

def ViewDetails(request):
    if request.method == 'GET':
        global details, username
        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="" >'
        arr = ['University Name','Student ID','Student Name','School Details','Course Name','Joining Date']
        output += "<tr>"
        for i in range(len(arr)):
            output += "<th>"+font+arr[i]+"</th>"
        readDetails('enrollstudent')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[1] == username:
                output += "<tr><td>"+font+array[0]+"</td>"
                output += "<td>"+font+array[1]+"</td>"
                output += "<td>"+font+array[2]+"</td>"
                output += "<td>"+font+array[3]+"</td>"
                output += "<td>"+font+array[4]+"</td>"
                output += "<td>"+font+array[5]+"</td>"
        context= {'data':output}        
        return render(request, 'ViewDetails.html', context)  


def AccessOwnCertificate(request):
    if request.method == 'GET':
        global details
        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="" >'
        arr = ['University Name','Certificate ID', 'Student ID','Certificate Details','Issue Date','File Name','Hashcode','Certificate']
        output += "<tr>"
        for i in range(len(arr)):
            output += "<th>"+font+arr[i]+"</th>"
        readDetails('credential')
        access_certificate = details.split("\n")
        for i in range(len(access_certificate)-1):
            array = access_certificate[i].split("#")
            if array[2] == username:
                output += "<tr><td>"+font+array[0]+"</td>"
                output += "<td>"+font+array[1]+"</td>"
                output += "<td>"+font+array[2]+"</td>"
                output += "<td>"+font+array[3]+"</td>"
                output += "<td>"+font+array[4]+"</td>"
                output += "<td>"+font+array[5]+"</td>"
                output += "<td>"+font+array[6]+"</td>"
                '''
                content = api.get_pyobj(array[5])
                content = pickle.loads(content)
                if os.path.exists('StudentCredentialApp/static/certificates/'+array[4]):
                    os.remove('StudentCredentialApp/static/certificates/'+array[4])
                with open('StudentCredentialApp/static/certificates/'+array[4], "wb") as file:
                    file.write(content)
                file.close()
                '''
                output+='<td><img src=static/certificates/'+array[1]+'.png  width=400 height=400></img></td>'    
        context= {'data':output}        
        return render(request, 'AccessOwnCertificate.html', context)



def GrantAccess(request):
    if request.method == 'GET':
        global details, username
        output = '<table class="data-table" align="center" width="100%">'
        font = '<font size="" >'
        arr = ['Student ID','Company Name','Access Status','Grant Access']
        output += "<tr>"
        for i in range(len(arr)):
            output += "<th>"+font+arr[i]+"</th>"
        readDetails('accessrequest')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[0] == username:
                output += "<tr><td>"+font+array[0]+"</td>"
                output += "<td>"+font+array[1]+"</td>"
                output += "<td>"+font+array[2]+"</td>"
                output += '<td><a href=\'GrantAccessAction?t1=' + array[0] + '&t2=' + array[1] + '\' class="grant-access-button"><font size=3 color="white">Click Here</font></a></td></tr>'
        context= {'data':output}        
        return render(request, 'GrantAccess.html', context)  

def GrantAccessAction(request):
    if request.method == 'GET':
        global details, username, company_name
        sid = request.GET.get('t1', False)
        company = request.GET.get('t2', False)
        data = ""
        readDetails('accessrequest')
        arr = details.split("\n")
        status = "none"
        for i in range(len(arr)-1):
            array = arr[i].split("#")
            if array[0] != sid and array[1] != company:
                data+=array[0]+"#"+array[1]+"#"+array[2]+"\n"
        data+=sid+"#"+company+"#Accepted\n"
        saveDataBlockChain(data,"accessrequest")
        context = {"data":"Access Request granted to company: "+company}
        return render(request, 'StudentScreen.html', context)
        










        

