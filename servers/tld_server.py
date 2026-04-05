import time
from dns_message import DNSMessage

class TLDServer:
    """
    Simulates a Top-Level Domain (TLD) Name Server (e.g., .com, .org).
    Directs queries to the authoritative name server for a specific domain.
    """
    def __init__(self, tld: str):
        self.tld = tld.lower()
        # Contact mappings tracking precisely purchased domain names (e.g., 'google.com') 
        # to their ultimate destination `Authoritative` Entity Server logic boundaries.
        self.authoritative_servers = {}

    def register_authoritative_server(self, domain: str, server_reference):
        self.authoritative_servers[domain.lower()] = server_reference

    def handle_query(self, message: DNSMessage):
        # DRY RUN FLOW (TLD):
        # TLD guarantees the query matches its designated macro region, and searches precisely
        # matching against its array values to deduce the owner authority.
        print(f"[TLD]       ⚙️  Processing query for '{message.domain}'...")
        time.sleep(1) # Simulates network geographic routing transit time from Root -> TLD datacenters
        domain = message.domain.lower()
        
        tld_extracted = domain.split('.')[-1]
        
        # Logic boundary verification: Stops misrouting if the `.com` TLD was accidentally sent an `.org` 
        if tld_extracted != self.tld:
            print(f"[TLD]       ❌ Error: TLD mismatch. Expected '.{self.tld}', got '.{tld_extracted}'")
            return "TLD Mismatch"
            
        # Analyze whether the specific corporate URL exists registered in this `.com`'s database list.
        if domain in self.authoritative_servers:
            print(f"[TLD]       📍 Forwarding to Authoritative Server for '{domain}'...")
            print(f"\n[NETWORK]   🌐 Querying Authoritative Server...")
            
            # Withdraw the mapped AuthoritativeServer instance mapping and transit operation
            auth_server = self.authoritative_servers[domain]
            return auth_server.handle_query(message)
        else:
            print(f"[TLD]       ❌ Error: No Authoritative Server registered for '{domain}'")
            return "Authoritative Server not found"
