# Copyright (c) 2025, gagan and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document
import frappe
import requests
import time

class NoteEntry(Document):
	pass
@frappe.whitelist()
def get_recent_notes():
		notes = frappe.get_all(
			"Note Entry",
			fields=["note_title","content","published_date","author"],
			order_by="published_date desc",
			limit=3		  
		)
		return notes

@frappe.whitelist()
def get_notes_by_author(author):
	notes=frappe.get_all(
          "Note Entry",
		  filters={"author": author},
		  fields=["note_title","content","published_date","author"],
		  order_by="published_date desc"
	)
	return notes

@frappe.whitelist()
def delete_note_entry(note_name):
	note=frappe.get_doc("Note Entry",note_name)
	note.delete()
	return "Note Entry Deleted Successfully"

@frappe.whitelist()
def update_note_entry(note_name,field_name,content):
	note=frappe.get_doc("Note Entry",note_name)
	setattr(note,field_name,content)
	note.save()
	return f"{note_name} updated suceesfully"

@frappe.whitelist()
def create_note_entry():
	note=frappe.get_doc({
	"doctype":"Note Entry",
	"note_title":"Book through api",
	"content":"This is created using api",
	"published_date":"2025-11-28",
	"author":"gagan2"
	})
	note.insert()
	return "Note Entry Created Successfully"

@frappe.whitelist()
def create_note_dynamic(note_title,content,published_date,author):
	note=frappe.get_doc({
		"doctype":"Note Entry",
		"note_title":note_title,
		"content":content,
		"published_date":published_date,
		"author":author
	})
	note.insert()
	return "Note" f"{note_title} Successfully created"


@frappe.whitelist()
def get_quotation(name):
	quotation=frappe.get_doc("Quotation",name)
	return quotation

@frappe.whitelist()
def update_quotation(name,transaction_date):
	quotation=frappe.get_doc("Quotation",name)
	quotation.transaction_date=transaction_date
	quotation.save()
	return f"Quotation{transaction_date} updated suceessfully"

@frappe.whitelist()
def delete_quotation(name):
	quotation=frappe.get_doc("Quotation",name)
	quotation.delete()
	return "Quotation deleted succesfully"


@frappe.whitelist()

def create_note_via_rest(note_title,content,published_date,author):
	url="http://localhost:8000/api/resource/Note Entry"
	api_key="5faf30c6d6b247d"
	api_secret="0624eebb3fc5aab"

	headers={
		"content-type":"application/json",
		"Accept":"application/json",
		"Authorization": f"token {api_key}:{api_secret}"
	}

	payload={
		"note_title":note_title,
		"content":content,
		"published_date":published_date,
		"author":author
	}

	response=requests.post(url,json=payload,headers=headers)

	return response.json()


# @frappe.whitelist()
# def create_note2_via_rest():
# 	url="http://localhost:8000/api/resource/Note Entry2"
# 	api_key="5faf30c6d6b247d"
# 	api_secret="0624eebb3fc5aab"

# 	headers={
# 		"content-type":"application/json",
# 		"Accept":"application/json",
# 		"Authorization": f"token {api_key}:{api_secret}"
# 	}	

# 	payload={
# 		"note_title":"Note via REST API 2",
# 		"content":"This note is created using REST API 2",
# 		"published_date":"2025-11-28",
# 		"author":"gagan2"
# 	}
# 	response=requests.post(url,json=payload,headers=headers)

# 	return response.json()

@frappe.whitelist()
def create_note2_via_rest():

    url = "http://localhost:8000/api/resource/Note%20Entry2"

    api_key = "5faf30c6d6b247d"
    api_secret = "0624eebb3fc5aab"

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
        "Authorization": f"token {api_key}:{api_secret}"
    }

    payload = {
        "note_title": "Note via REST API 2",
        "content": "This note is created using REST API 2",
        "published_date": "2025-11-28",
        "author": "gagan2"
    }

    response = requests.post(url, json=payload, headers=headers)

    print("\n\nAPI RESPONSE:", response.json(), "\n\n")  

    return response.json()

@frappe.whitelist()
def get_linked_customers():
	user=frappe.session.user

	if user=="Guest":
		frappe.throw("User not authenticated",frappe.AuthenticationError)

	#finding the contacts where  email_id child table contains this user email id ,,to get all contacts linked(from contact email child table) with the user()
	contaact_names=frappe.get_all(
		"Contact Email",
		filters={"email_id":user},
		fields=["parent"]
	)
    #parent-the Contact linked to that email
	if not contaact_names:
		return{
			"message":{
				"status":"success",
				"message":"User not linked with nay custoemrs",
				"data":{"customers":[]}
			},
			"filter_applied":{"user":user}
		}
	#will list the  Contact name this email belongs
	contacts=[c["parent"] for c in contaact_names]
     
	 #all Customers linked to the list of Contacts ,link_name -Customer name
	customer_links=frappe.get_all(
		"Dynamic Link",
		filters={
			"parent":["in",contacts],
			"link_doctype":"Customer"
		},
		fields=["link_name"]
	)
    
	customers=[cl["link_name"] for cl in customer_links]

	return{
		# "message":{
			"status":"success",
			"message":f"User is linked with{len(customers)} customers",
			"data":{
				"customers":customers
			},
		# },
		"filter_applied":{
			"user":user
			}
	}

@frappe.whitelist()
def test_event():
	frappe.publish_realtime("my_test_event",{"message":"This is a test event from server side"}

	)

@frappe.whitelist()
def long_process():
	for i in range(1,11):
		time.sleep(1)
		frappe.publish_progress(
			i*10,
			title="processing...",
			description=f"Completed {i} out of 10 steps"
		)
	return "Long process completed"
