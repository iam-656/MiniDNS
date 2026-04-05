from client import DNSClient
from servers.root_server import RootServer
from servers.tld_server import TLDServer
from servers.authoritative_server import AuthoritativeServer

def main():
    print("Initializing DNS System Simulation...")
    
    # ----------------------------------------------------
    # DRY RUN STEP 1: INITIALIZING THE INFRASTRUCTURE
    # ----------------------------------------------------
    # 1. Start the Root DNS Server. The Root server sits at the 
    # very top of the DNS hierarchy. Its only job is to direct 
    # queries down to the correct Top Level Domain (TLD) servers.
    root = RootServer()
    
    # 2. Start a TLD Server explicitly assigned to manage '.com' domains.
    com_tld = TLDServer("com")
    
    # 3. Tell the Root Server that if anyone asks it about a '.com' 
    # domain, it should forward the request to our 'com_tld' server.
    root.register_tld_server("com", com_tld)
    
    # 4. Start two distinct Authoritative Servers. These servers represent
    # companies hosting their actual IP data (like Google and Yahoo).
    google_auth = AuthoritativeServer("GoogleAuth")
    yahoo_auth = AuthoritativeServer("YahooAuth")
    
    # 5. Register our specific authoritative servers with the '.com' TLD Server. 
    # This simulates how purchasing a '.com' domain informs the TLD where to route internet traffic.
    com_tld.register_authoritative_server("google.com", google_auth)
    com_tld.register_authoritative_server("yahoo.com", yahoo_auth)
    
    # ----------------------------------------------------
    # DRY RUN STEP 2: LAUNCHING THE CLIENT (STUB RESOLVER)
    # ----------------------------------------------------
    # We initialize our client device (like the network controller on an iPhone)
    # and give it the address of the Root server to act as a gateway for internet lookup!
    client = DNSClient(root)
    
    print("\nDNS Simulation Ready!")
    print("Supported domains in this simulation: google.com, yahoo.com")
    
    # 3. Take User Input
    try:
        domain = input("\nEnter a domain to resolve: ").strip()
    except (EOFError, KeyboardInterrupt):
        return
        
    if not domain:
        print("No domain entered. Exiting.")
        return
        
    # ----------------------------------------------------
    # DRY RUN STEP 3: EXECUTE THE FIRST RESOLUTION (CACHE MISS)
    # ----------------------------------------------------
    # When we search a domain for the very first time, the client's internal `DNSCache` 
    # is totally empty. This forces the client to traverse out into the network to explicitly ask 
    # the Root -> TLD -> Authoritative servers down the chain.
    print(f"\n>> FIRST REQUEST FOR: {domain}")
    response_1 = client.resolve(domain)
    if not isinstance(response_1, str): 
        response_1.print_details()
    else:
        print(response_1)
        
    # ----------------------------------------------------
    # DRY RUN STEP 4: EXECUTE THE SECOND RESOLUTION (CACHE HIT)
    # ----------------------------------------------------
    # Because Step 3 successfully returned a response, the `DNSClient` saved that payload 
    # into its `cache`. Now, searching the exact same domain immediately succeeds locally! 
    # It completely skips sending a `DNSMessage` outward to the network/external servers.
    print(f"\n>> SECOND REQUEST FOR: {domain} (Demonstrating Cache)")
    response_2 = client.resolve(domain)
    if not isinstance(response_2, str): 
        response_2.print_details()
    else:
        print(response_2)

if __name__ == "__main__":
    main()
