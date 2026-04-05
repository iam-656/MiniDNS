from cache import DNSCache
from dns_message import DNSMessage
from servers.root_server import RootServer

class DNSClient:
    """
    Simulates a DNS Client / Stub Resolver.
    Checks local cache or queries the Root server recursively to resolve queries.
    """
    def __init__(self, root_server: RootServer):
        # The client needs a starting network boundary reference (The Root server)
        self.root_server = root_server
        # The client maintains a local DNS Cache mechanism with a strict size limit
        self.cache = DNSCache(limit=3)

    def resolve(self, domain_name: str) -> DNSMessage:
        print(f"\n" + "="*60)
        print(f"[CLIENT]    🟢 Initiating DNS Resolution for '{domain_name}'")
        
        # DRY RUN FLOW: The OS Stub Resolver ALWAYS checks local cache first!
        # Step 1: Query the `DNSCache` dictionary for an already known address.
        print(f"[CACHE]     🔍 Checking local cache...")
        cached_response = self.cache.get(domain_name)
        
        if cached_response:
            # DRY RUN FLOW: Local Cache hit occurred. The function short-circuits here instantly.
            print("="*60)
            return cached_response

        # DRY RUN FLOW: Cache Miss. Record isn't located locally, meaning we hit the network.
        # Step 2: Form a `DNSMessage` query capsule to transmit through the DNS server hierarchy.
        print(f"[CACHE]     ❌ Cache MISS. Proceeding to network resolution.\n")
        query = DNSMessage(domain=domain_name)
        
        # Step 3: Transmit the query generic payload to our assigned `RootServer`. 
        # In this recursive simulation layout, `root_server.handle_query()` acts as a domino, 
        # calling the matching TLD server -> which calls Auth Server -> returning the combined answer backwards.
        print(f"[NETWORK]   🌐 Querying Root Server...")
        response = self.root_server.handle_query(query)
        
        # Step 4: After the far-remote DNS tree logic generates matching results and bubbles the array back, 
        # we evaluate the payload and process the response...
        print(f"\n[CLIENT]    📥 Received Response from Network.")
        
        # We save it permanently back into our local `DNSCache` (if it was a valid dictionary) 
        # to ensure the next time we need this site, we get an absolute 0-latency Cache HIT.
        self.cache.put(domain_name, response)
        
        print("="*60)
        return response
