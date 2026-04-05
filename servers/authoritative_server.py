import time
from typing import Union
from dns_message import DNSMessage
from records import DNSRecord, REALISTIC_DNS_RECORDS

class AuthoritativeServer:
    """
    Simulates an Authoritative Name Server.
    Resolves domains based on REALISTIC_DNS_RECORDS.
    """
    def __init__(self, name: str = "AuthServer"):
        self.name = name

    def handle_query(self, message: DNSMessage) -> Union[DNSMessage, str]:
        print(f"[AUTH]      ⚙️  Processing query for '{message.domain}'...")
        time.sleep(1) # Simulate network latency
        domain = message.domain.lower()
        
        # Look up domain in records.py
        if domain in REALISTIC_DNS_RECORDS:
            print(f"[AUTH]      ✅ Domain found! Constructing DNS Response...")
            domain_records = REALISTIC_DNS_RECORDS[domain]
            
            message.is_response = True
            
            # Fill message.answer (A records)
            if "A" in domain_records:
                for ip in domain_records["A"]:
                    message.answer.append(DNSRecord(domain, "A", 300, ip))
                    
            # Fill message.ns (NS records)
            if "NS" in domain_records:
                for ns in domain_records["NS"]:
                    message.ns.append(DNSRecord(domain, "NS", 86400, ns))
                    
            # Fill message.mx (MX records)
            if "MX" in domain_records:
                for mx in domain_records["MX"]:
                    message.mx.append(DNSRecord(domain, "MX", 3600, mx))
            
            return message
        else:
            print(f"[AUTH]      ❌ Domain '{domain}' not found in zone records.")
            return "Domain not found"
