from typing import Dict, Any
from dns_message import DNSMessage

class DNSCache:
    """A cache mechanism for DNS responses using FIFO eviction."""
    def __init__(self, limit: int = 3):
        self.entries: Dict[str, Any] = {}
        self.limit = limit

    def get(self, domain: str):
        """Retrieve a stored response from cache if available."""
        domain = domain.lower()
        if domain in self.entries:
            print(f"[CACHE]     ✅ Cache HIT! Returning stored response.")
            return self.entries[domain]
        else:
            return None

    def put(self, domain: str, response):
        """Store a response in cache, evicting the oldest if at limit (FIFO)."""
        if not isinstance(response, DNSMessage) or not response.answer:
            print(f"[CACHE]     ⚠️  Invalid response. Not storing in cache.")
            return

        domain = domain.lower()
        
        if domain not in self.entries:
            if len(self.entries) >= self.limit:
                # FIFO eviction
                first_key = next(iter(self.entries))
                del self.entries[first_key]
                print(f"[CACHE]     🗑️  EVICTION: Cache limit ({self.limit}) reached. Removed '{first_key}'.")
            
        self.entries[domain] = response
        print(f"[CACHE]     💾 Stored DNS Response for '{domain}' in cache.")
