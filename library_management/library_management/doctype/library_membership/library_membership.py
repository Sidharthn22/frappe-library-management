# Copyright (c) 2026, Sidharth N and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class LibraryMembership(Document):
    # begin: auto-generated types
    # This code is auto-generated. Do not modify anything in this block.

    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from frappe.types import DF

        amended_from: DF.Link | None
        from_date: DF.Date | None
        full_name: DF.Data | None
        library_member: DF.Link
        paid: DF.Check
        to_date: DF.Date | None
    # end: auto-generated types

    _DOCTYPE_NAME = "Library Membership"

    def before_submit(self):
        exists = frappe.db.exists(
            "Library Membership",
            {
                "library_member": self.library_member,
                "docstatus": 1,
                "to_date": (">", self.from_date),
            },
        )
        if exists:
            frappe.throw("There is an active membership for this member")