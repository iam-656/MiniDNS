import time
from dns_message import DNSMessage

class TLDServer:
    """
    Simulates a Top-Level Domain (TLD) Name Server (e.g., .com, .org).
    Directs queries to the authoritative name server for a specific domain.
    """
    def __init__(self, tld: str):
        self.tld = tld.lower()
        self.authoritative_servers = {}

    def register_authoritative_server(self, domain: str, server_reference):
        self.authoritative_servers[domain.lower()] = server_reference

    def handle_query(self, message: DNSMessage):
        print(f"[TLD]       ⚙️  Processing query for '{message.domain}'...")
        time.sleep(1) # Simulate network latency
        domain = message.domain.lower()
        
        # Extract TLD from domain
        tld_extracted = domain.split('.')[-1]
        
        if tld_extracted != self.tld:
            print(f"[TLD]       ❌ Error: TLD mismatch. Expected '.{self.tld}', got '.{tld_extracted}'")
            return "TLD Mismatch"
            
        if domain in self.authoritative_servers:
            print(f"[TLD]       📍 Forwarding to Authoritative Server for '{domain}'...")
            print(f"\n[NETWORK]   🌐 Querying Authoritative Server...")
            auth_server = self.authoritative_servers[domain]
            return auth_server.handle_query(message)
        else:
            print(f"[TLD]       ❌ Error: No Authoritative Server registered for '{domain}'")
            return "Authoritative Server not found"
