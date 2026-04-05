from typing import Dict, Any
from dns_message import DNSMessage

class DNSCache:
    """A cache mechanism for DNS responses using FIFO eviction."""
    def __init__(self, limit: int = 3):
        # We simulate memory allocation cache using a fast Python Dictionary (Hash Map keys)
        self.entries: Dict[str, Any] = {}
        # Max capacity enforced; avoids catastrophic RAM blowouts for large queries
        self.limit = limit

    def get(self, domain: str):
        """Retrieve a stored response from cache if available."""
        # DRY RUN FLOW: Performs a Hash lookup mapped natively against the requested string constraint.
        domain = domain.lower()
        if domain in self.entries:
            print(f"[CACHE]     ✅ Cache HIT! Returning stored response.")
            return self.entries[domain]  # Return fully prepared DNSMessage instantly! O(1) Time complexity.
        else:
            return None # Blank out - signals the Client it must query the outer internet!

    def put(self, domain: str, response):
        """Store a response in cache, evicting the oldest if at limit (FIFO)."""
        # Network Failsafe: Ensures we don't accidentally cache strings marking failure timeouts
        # Validates and exclusively stores successful DNSMessage components preventing broken states.
        if not isinstance(response, DNSMessage) or not response.answer:
            print(f"[CACHE]     ⚠️  Invalid response. Not storing in cache.")
            return

        domain = domain.lower()
        
        if domain not in self.entries:
            # DRY RUN FLOW (EVICTION ROUTINE):
            # If our cache capacity metric crosses the threshold limit (e.g. 3), we deploy FIFO (First In, First Out).
            if len(self.entries) >= self.limit:
                # Python >= 3.7 dicts maintain chronological insertion indexing automatically!
                # By pulling `next(iter())`, we explicitly snag the absolute OLDEST 
                # record currently squatting in the cache and delete it safely to allocate footprint blocks.
                first_key = next(iter(self.entries))
                del self.entries[first_key]
                print(f"[CACHE]     🗑️  EVICTION: Cache size limit ({self.limit}) reached. Removed '{first_key}'.")
            
        # Write the new, freshest routing index backward into our cache mapping.
        self.entries[domain] = response
        print(f"[CACHE]     💾 Stored DNS Response for '{domain}' in cache.")
