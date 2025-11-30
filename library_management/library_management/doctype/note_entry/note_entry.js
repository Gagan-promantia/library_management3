// Copyright (c) 2025, gagan and contributors
// For license information, please see license.txt

// frappe.ui.form.on("Note Entry", {
// 	refresh(frm) {

// 	},
// });

// frappe.ui.form.on("Note Entry",{
//     refresh(frm){
//         frm.add_custom_button("Create Note(REST)",function(){
//             let d=new frappe.ui.Dialog({
//                 title:"Create Note via REST API",
//                 fields:[
//                     {label:"Title",fieldname:"note_title",fieldtype:"Data",reqd:1},
//                     {label:"Content",fieldname:"content",fieldtype:"Text",reqd:1},
//                     {label:"Author",fieldname:"author",fieldtype:"Data",reqd:1},
//                     {label:"Published Date",fieldname:"published_date",fieldtype:"Date",reqd:1}
//                 ],
//                 primary_action_label:"Create Note",
//                 primary_action(values){
//                     frappe.call({
//                         method:"library_management.library_management.doctype.note_entry.note_entry.create_note_via_rest",
//                         args:values,
//                         callback(r) {
//                             console.log(r.message);
//                             frappe.msgprint("Document Created: " + r.message.data.name);
//                             d.hide();
//                             frappe.set_route("Form", "Note Entry", r.message.data.name);
//                         }
//                     });
//                 }
//             });
//             d.show();
//         });
//     }

// });
frappe.ui.form.on("Note Entry", {
    refresh(frm) {
        if (frm.doc.docstatus === 1) {

            frm.add_custom_button("Create Note Entry 2 (REST)", function () {

                frappe.call({
                    method: "library_management.library_management.doctype.note_entry.note_entry.create_note2_via_rest",
                    callback(r) {

                        console.log("API Response:", r.message);

                        if (r.message && r.message.data) {
                            let new_doc = r.message.data.name;

                            frappe.msgprint("Note Entry2 Created: " + new_doc);

                           
                            frappe.set_route("Form", "Note Entry2", new_doc);
                        }
                        else {
                            frappe.msgprint("Error creating Note Entry2");
                        }
                    }
                });

            });

        }
    }
});


frappe.ui.form.on("Note Entry", {
    refresh(frm) {

        // Test Realtime Button
        frm.add_custom_button("Test Real time", () => {
            frappe.call({
                method: "library_management.library_management.doctype.note_entry.note_entry.test_event"
            });
        });

        // Progress Bar Button
        frm.add_custom_button("Show Progress Bar", () => {
            frappe.call({
                method: "library_management.library_management.doctype.note_entry.note_entry.long_process"
            });
        });

    }
});

// Realtime Event Listener
frappe.realtime.on("my_test_event", (data) => {
    frappe.msgprint("Real-time Event Received: " + data.message);
});

// frm.add_custom_button("Stop Realtime", () => {
//     frappe.realtime.off("my_test_event");
//     frappe.msgprint("Realtime listener turned OFF!");
// });

