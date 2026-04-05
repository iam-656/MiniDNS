from cache import DNSCache
from dns_message import DNSMessage
from servers.root_server import RootServer

class DNSClient:
    """
    Simulates a DNS Client / Stub Resolver.
    Checks local cache or queries the Root server recursively to resolve queries.
    """
    def __init__(self, root_server: RootServer):
        self.root_server = root_server
        self.cache = DNSCache(limit=3)

    def resolve(self, domain_name: str) -> DNSMessage:
        print(f"\n" + "="*60)
        print(f"[CLIENT]    🟢 Initiating DNS Resolution for '{domain_name}'")
        
        # 1. Check cache
        print(f"[CACHE]     🔍 Checking local cache...")
        cached_response = self.cache.get(domain_name)
        
        if cached_response:
            print("="*60)
            return cached_response

        # 2. Cache Miss
        print(f"[CACHE]     ❌ Cache MISS. Proceeding to network resolution.\n")
        query = DNSMessage(domain=domain_name)
        
        print(f"[NETWORK]   🌐 Querying Root Server...")
        response = self.root_server.handle_query(query)
        
        # 3. Process Response
        print(f"\n[CLIENT]    📥 Received Response from Network.")
        self.cache.put(domain_name, response)
        
        print("="*60)
        return response
