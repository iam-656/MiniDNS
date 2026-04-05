import time
from dns_message import DNSMessage

class RootServer:
    """
    Simulates a DNS Root Name Server.
    Responsible for directing queries to the appropriate TLD server.
    """
    def __init__(self):
        # Operates as a simple connection database mapping TLDs strings (e.g., 'com', 'org') 
        # straight to the target `TLDServer` memory reference executing it.
        self.tld_servers = {}

    def register_tld_server(self, tld: str, server_reference):
        self.tld_servers[tld.lower()] = server_reference

    def handle_query(self, message: DNSMessage):
        # DRY RUN FLOW (ROOT REGISTRY):
        # The Root server constitutes an absolute macro switchboard. It avoids detailed parsing 
        # and simply rips out the suffix logic.
        print(f"[ROOT]      ⚙️  Processing query for '{message.domain}'...")
        time.sleep(1) # Simulates network traversal latency geographically pinging a root backbone
        domain = message.domain.lower()
        
        # Splitting "google.com" against `.` results in array ["google", "com"]. 
        # Fetching the [-1] element ensures we only isolate "com".
        parts = domain.split('.')
        tld_extracted = parts[-1] if len(parts) > 1 else ""
        
        # Check if the extracted TLD sequence exists explicitly in our root array roster map.
        if tld_extracted in self.tld_servers:
            # Structural Match Located!
            print(f"[ROOT]      📍 Extracted TLD: '.{tld_extracted}'. Forwarding to TLD Server...")
            print(f"\n[NETWORK]   🌐 Querying TLD Server (.{tld_extracted})...")
            
            # Extract the raw `TLDServer` linked mapping generated from the dictionary initialization!
            tld_server = self.tld_servers[tld_extracted]
            # Recursively propel execution down toward the specific TLD handler.
            return tld_server.handle_query(message)
        else:
            print(f"[ROOT]      ❌ Error: No TLD Server registered for '.{tld_extracted}'")
            return "TLD Server not found"
