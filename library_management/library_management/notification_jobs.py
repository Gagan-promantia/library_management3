import frappe
from frappe.utils.pdf import get_pdf
from frappe.utils.pdf import get_pdf
from frappe.utils.print_format import print_by_name


# def send_email_every_10_minutes():
#     frappe.enqueue(
#         #"library_management.library_management.doctype.notification.notification.send_email_notification",
#         "library_management.library_management.notification_jobs.send_email_job",
#         queue="default",
#     )

# def send_email_job():
#     frappe.sendmail(
#         recipients=["grgagan21@gmail.com"],
#         subject="Scheduled Email Notification",
#         message="This email is sent every 10 minutes from Library Management scheduler."
#     )
    


#Generate PDF for General Ledger (Report)
def get_general_ledger_pdf():
    # Generate HTML for the report using print_by_name
    html = print_by_name(
        doctype="Report",
        name="General Ledger",
        print_format=None,
        doc=None
    )

    # Convert HTML → PDF
    pdf_data = get_pdf(html)

    return {
        "fname": "General Ledger.pdf",
        "fcontent": pdf_data
    }

#Generate PDF for Print Format (Goods Receipt Note Format)
def get_purchase_receipt_pdf():
    html = print_by_name(
        doctype="Purchase Receipt",
        name="PR-25-00001",
        print_format="Goods Receipt Note Format",
        doc=None
    )

    pdf_data = get_pdf(html)

    return {
        "fname": "Goods Receipt Note.pdf",
        "fcontent": pdf_data
    }

#Fetch your Note Entry attachment
def get_note_entry_attachment():
    files = frappe.get_all(
        "File",
        filters={
            "attached_to_doctype": "Note Entry",
            "attached_to_name": "svmh9207kq"
        },
        fields=["name", "file_name"]
    )

    if not files:
        return None

    file_doc = frappe.get_doc("File", files[0].name)
    file_content = file_doc.get_content()

    return {
        "fname": file_doc.file_name,
        "fcontent": file_content
    }

def send_email():
    attachments = []

    # 1st attachment: Note Entry file
    note_file = get_note_entry_attachment()
    if note_file:
        attachments.append(note_file)

    # 2nd attachment: General Ledger PDF
    report_pdf = get_general_ledger_pdf()
    attachments.append(report_pdf)

    # 3rd attachment: Print Format PDF
    pr_pdf = get_purchase_receipt_pdf()
    attachments.append(pr_pdf)

    # Send email
    frappe.sendmail(
        recipients=["grgagan21@gmail.com"],
        subject="Monthly Email Report",
        template="Monthly Report Email",  # the Email Template you created
        attachments=attachments
    )


def send_email_every_month():
    frappe.enqueue(
        "library_management.library_management.notification_jobs.send_email",
        queue="default"
    )
