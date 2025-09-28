from collections import UserDict
from typing import Optional
from record import Record

class AddressBook(UserDict):
    def add_record(self, record: Record) -> None:
        key = record.id
        if key in self.data:
            raise KeyError(f"Record with ID '{key}' already exists")
        self.data[key] = record

    def find(self, contact_name: str) -> Record:
        for record in self.data.values():
            if record.name.value == contact_name:
                return record
        raise KeyError("Contact not found")

    def find_by_id(self, record_id: str) -> Optional[Record]:
        return self.data.get(record_id)

    def delete(self, contact_name: str) -> None:
        record = self.find(contact_name)
        del self.data[record.id]

    def delete_by_id(self, record_id: str) -> None:
        if record_id not in self.data:
            raise KeyError("Record not found")
        del self.data[record_id]