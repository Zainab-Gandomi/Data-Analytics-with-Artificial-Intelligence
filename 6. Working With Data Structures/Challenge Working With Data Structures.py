
# Write your code here
employee = { "full name": "Rosalie",
             "role": "Data analyst",
             "office number": 777-555-888 ,
             "contact section" :{ "emails": ["rosalie@personal.com"], "phone number":  555-1234},
             "team members":[ "AAA"," BBB","CCC"]
             }
             

# print her full name and role on one line            
print(employee["full name"] + ", " + employee["role"])


#Two new colleagues have joined Rosalie's team.
#Create a list with their names.
#Add them to Rosalie's team list.
employee["team members"].extend(["DDD","EEE"])

#Print the updated list of team members.
print(employee["team members"])

#Rosalie now has a new work email.
#Check whether her work email address is already in her list of emails.
print(True if "rosale@work.com" in employee["contact section"]["emails"]  else False)

#If not, add it to the beginning of the list.
employee["contact section"]["emails"].insert(0,"rosale@work.com")

#Print the updated list of emails.
print(employee["contact section"]["emails"])

