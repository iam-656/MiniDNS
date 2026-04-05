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
        # DRY RUN FLOW (AUTHORITATIVE):
        # Because we're at the very bottom of the lookup chain hierarchy; this Entity serves as the primary master.
        # It references its internal JSON/Dictionary database configuration files to extract actual IP's!
        print(f"[AUTH]      ⚙️  Processing query for '{message.domain}'...")
        time.sleep(1) # Simulates hardware latency executing disk lookups on authoritative zone tables
        domain = message.domain.lower()
        
        # Probe our master `records.py` hash mapping directly supporting DNS lookup verification.
        if domain in REALISTIC_DNS_RECORDS:
            print(f"[AUTH]      ✅ Domain found! Constructing DNS Response...")
            domain_records = REALISTIC_DNS_RECORDS[domain]
            
            # Switch the state variable tracker -> Designating packet is now actively flowing backward 
            message.is_response = True
            
            # Data parsing loop inserting standard IPv4 Node Addresses ('A' constraints)
            if "A" in domain_records:
                for ip in domain_records["A"]:
                    message.answer.append(DNSRecord(domain, "A", 300, ip))
                    
            # Insert localized delegation Nameserver Pointers ('NS' constraints)
            if "NS" in domain_records:
                for ns in domain_records["NS"]:
                    message.ns.append(DNSRecord(domain, "NS", 86400, ns))
                    
            # Insert localized Mail Route Handling arrays Priorities ('MX' constraints)
            if "MX" in domain_records:
                for mx in domain_records["MX"]:
                    message.mx.append(DNSRecord(domain, "MX", 3600, mx))
            
            # Because the query is fully loaded into our single message object capsule; we RETURN it!
            # The execution seamlessly resolves bubbling consecutively backwards -> Auth -> TLD -> Root -> Client.
            return message
        else:
            print(f"[AUTH]      ❌ Domain '{domain}' not found in zone records.")
            return "Domain not found"
