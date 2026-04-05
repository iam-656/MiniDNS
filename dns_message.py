import random
from typing import List
from records import DNSRecord

class DNSMessage:
    """
    Represents a simulated DNS message payload structure.
    This capsule ferries parameters cleanly through the network stack routing functions.
    """
    
    def __init__(self, domain: str, is_response: bool = False, msg_id: int = None):
        # 16-bit identifier (Unique Session Tracking ID utilized natively by structural UDP DNS Packets)
        self.id = msg_id if msg_id is not None else random.randint(1, 65535)
        # Structural state designation flag tracking if this is an outward 'Query' or returning 'Response' 
        self.is_response = is_response
        # Target string metric (The raw domain variable pushed downward to map lookup indices sequentially)
        self.domain = domain.lower()
        
        # Zone Arrays initialized completely empty; to be strictly populated exclusively underneath Authoritative layers
        self.answer: List[DNSRecord] = [] # Formatter for pure resolution pointers (e.g., IPv4)
        self.ns: List[DNSRecord] = []     # Formatter for relative zone distribution limits (e.g., ns1)
        self.mx: List[DNSRecord] = []     # Formatter for Mail routing mapping directives (e.g., mail exchanger)

    def print_details(self):
        """Prints the details of the DNS message in a clean, readable UI format."""
        
        # DRY RUN OUTPUT GENERATOR:
        # Array iteration determining if the Answer block incorporates 'A' tracking records natively.
        a_records = [rec.value for rec in self.answer if rec.record_type == "A"]
        # Failsafe fallback ensuring primary parsing IP grabs [0] gracefully!
        primary_ip = a_records[0] if a_records else "No IP found"
        
        # Formatting console metrics matching expected Viva deployment strings
        print(f"\n{self.domain} / {primary_ip}")
        print("\n-- DNS INFORMATION --")
        
        # Format list variables splitting multiple addresses mapping utilizing .join comma concatenation!
        print("A:  " + (", ".join(a_records) if a_records else "None"))
        
        ns_records = [rec.value for rec in self.ns if rec.record_type == "NS"]
        print("NS: " + (", ".join(ns_records) if ns_records else "None"))
        
        mx_records = [rec.value for rec in self.mx if rec.record_type == "MX"]
        print("MX: " + (", ".join(mx_records) if mx_records else "None"))
        print("-" * 30)
