import time
from dns_message import DNSMessage

class RootServer:
    """
    Simulates a DNS Root Name Server.
    Responsible for directing queries to the appropriate TLD server.
    """
    def __init__(self):
        self.tld_servers = {}

    def register_tld_server(self, tld: str, server_reference):
        self.tld_servers[tld.lower()] = server_reference

    def handle_query(self, message: DNSMessage):
        print(f"[ROOT]      ⚙️  Processing query for '{message.domain}'...")
        time.sleep(1) # Simulate network latency
        domain = message.domain.lower()
        
        # Identify TLD
        parts = domain.split('.')
        tld_extracted = parts[-1] if len(parts) > 1 else ""
        
        if tld_extracted in self.tld_servers:
            print(f"[ROOT]      📍 Extracted TLD: '.{tld_extracted}'. Forwarding to TLD Server...")
            print(f"\n[NETWORK]   🌐 Querying TLD Server (.{tld_extracted})...")
            tld_server = self.tld_servers[tld_extracted]
            return tld_server.handle_query(message)
        else:
            print(f"[ROOT]      ❌ Error: No TLD Server registered for '.{tld_extracted}'")
            return "TLD Server not found"
