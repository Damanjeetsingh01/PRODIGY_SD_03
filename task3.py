import tkinter as tk
from tkinter import messagebox
import json
import os

CONTACTS_FILE = 'contacts.json'


class ContactApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Contact Management System")
        self.root.geometry("700x400")

        self.contacts = self.load_contacts()
        self.selected_index = None


        list_frame = tk.Frame(root, padx=10, pady=10)
        list_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        details_frame = tk.Frame(root, padx=10, pady=10)
        details_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)


        tk.Label(list_frame, text="Contacts", font=("Helvetica", 16)).pack()

        listbox_frame = tk.Frame(list_frame)
        listbox_frame.pack(fill=tk.BOTH, expand=True)

        self.listbox = tk.Listbox(listbox_frame, font=("Helvetica", 12))
        self.listbox.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        self.listbox.bind('<<ListboxSelect>>', self.on_contact_select)

        scrollbar = tk.Scrollbar(listbox_frame, orient=tk.VERTICAL)
        scrollbar.config(command=self.listbox.yview)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.listbox.config(yscrollcommand=scrollbar.set)

        self.populate_listbox()


        tk.Label(details_frame, text="Contact Details", font=("Helvetica", 16)).pack()

        form_frame = tk.Frame(details_frame, pady=10)
        form_frame.pack()

        tk.Label(form_frame, text="Name:", font=("Helvetica", 12)).grid(row=0, column=0, sticky="w", pady=5)
        self.name_entry = tk.Entry(form_frame, width=30, font=("Helvetica", 12))
        self.name_entry.grid(row=0, column=1)

        tk.Label(form_frame, text="Phone:", font=("Helvetica", 12)).grid(row=1, column=0, sticky="w", pady=5)
        self.phone_entry = tk.Entry(form_frame, width=30, font=("Helvetica", 12))
        self.phone_entry.grid(row=1, column=1)

        tk.Label(form_frame, text="Email:", font=("Helvetica", 12)).grid(row=2, column=0, sticky="w", pady=5)
        self.email_entry = tk.Entry(form_frame, width=30, font=("Helvetica", 12))
        self.email_entry.grid(row=2, column=1)


        button_frame = tk.Frame(details_frame)
        button_frame.pack(pady=20)

        tk.Button(button_frame, text="Add New", command=self.clear_form, font=("Helvetica", 12)).pack(side=tk.LEFT,
                                                                                                      padx=5)
        tk.Button(button_frame, text="Save", command=self.save_contact, font=("Helvetica", 12), bg="#4CAF50",
                  fg="white").pack(side=tk.LEFT, padx=5)
        tk.Button(button_frame, text="Delete", command=self.delete_contact, font=("Helvetica", 12), bg="#f44336",
                  fg="white").pack(side=tk.LEFT, padx=5)

    def load_contacts(self):
        if not os.path.exists(CONTACTS_FILE):
            return []
        try:
            with open(CONTACTS_FILE, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []

    def save_contacts_to_file(self):
        with open(CONTACTS_FILE, 'w') as f:
            json.dump(self.contacts, f, indent=4)

    def populate_listbox(self):
        self.listbox.delete(0, tk.END)
        for contact in self.contacts:
            self.listbox.insert(tk.END, contact['name'])

    def on_contact_select(self, event):
        selected = self.listbox.curselection()
        if not selected:
            return

        self.selected_index = selected[0]
        contact = self.contacts[self.selected_index]

        self.name_entry.delete(0, tk.END)
        self.name_entry.insert(0, contact['name'])
        self.phone_entry.delete(0, tk.END)
        self.phone_entry.insert(0, contact['phone'])
        self.email_entry.delete(0, tk.END)
        self.email_entry.insert(0, contact['email'])

    def clear_form(self):
        self.selected_index = None
        self.listbox.selection_clear(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.phone_entry.delete(0, tk.END)
        self.email_entry.delete(0, tk.END)

    def save_contact(self):
        name = self.name_entry.get().strip()
        phone = self.phone_entry.get().strip()
        email = self.email_entry.get().strip()

        if not name:
            messagebox.showerror("Error", "Name field cannot be empty.")
            return

        contact_data = {'name': name, 'phone': phone, 'email': email}

        if self.selected_index is not None:
            original_name = self.contacts[self.selected_index]['name']
            if name.lower() != original_name.lower() and any(c['name'].lower() == name.lower() for c in self.contacts):
                messagebox.showerror("Error", "A contact with this name already exists.")
                return
            self.contacts[self.selected_index] = contact_data
            messagebox.showinfo("Success", "Contact updated successfully.")
        else:
            if any(c['name'].lower() == name.lower() for c in self.contacts):
                messagebox.showerror("Error", "A contact with this name already exists.")
                return
            self.contacts.append(contact_data)
            messagebox.showinfo("Success", "Contact added successfully.")

        self.save_contacts_to_file()
        self.populate_listbox()
        self.clear_form()

    def delete_contact(self):
        if self.selected_index is None:
            messagebox.showwarning("Warning", "Please select a contact to delete.")
            return

        contact_name = self.contacts[self.selected_index]['name']
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete {contact_name}?"):
            self.contacts.pop(self.selected_index)
            self.save_contacts_to_file()
            self.populate_listbox()
            self.clear_form()
            messagebox.showinfo("Success", "Contact deleted successfully.")


if __name__ == "__main__":
    root = tk.Tk()
    app = ContactApp(root)
    root.mainloop()