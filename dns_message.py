import random
from typing import List
from records import DNSRecord

class DNSMessage:
    """Represents a simulated DNS message (Query or Response)."""
    
    def __init__(self, domain: str, is_response: bool = False, msg_id: int = None):
        # 16-bit integer ID
        self.id = msg_id if msg_id is not None else random.randint(1, 65535)
        self.is_response = is_response
        self.domain = domain.lower()
        
        # Sections
        self.answer: List[DNSRecord] = []
        self.ns: List[DNSRecord] = []
        self.mx: List[DNSRecord] = []

    def print_details(self):
        """Prints the details of the DNS message clearly in the requested format."""
        
        # Extract primary IP for the header
        a_records = [rec.value for rec in self.answer if rec.record_type == "A"]
        primary_ip = a_records[0] if a_records else "No IP found"
        
        print(f"\n{self.domain} / {primary_ip}")
        print("\n-- DNS INFORMATION --")
        
        print("A:  " + (", ".join(a_records) if a_records else "None"))
        
        ns_records = [rec.value for rec in self.ns if rec.record_type == "NS"]
        print("NS: " + (", ".join(ns_records) if ns_records else "None"))
        
        mx_records = [rec.value for rec in self.mx if rec.record_type == "MX"]
        print("MX: " + (", ".join(mx_records) if mx_records else "None"))
        print("-" * 30)
