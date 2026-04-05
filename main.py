from client import DNSClient
from servers.root_server import RootServer
from servers.tld_server import TLDServer
from servers.authoritative_server import AuthoritativeServer

def main():
    print("Initializing DNS System Simulation...")
    
    # 1. Setup Servers
    root = RootServer()
    com_tld = TLDServer("com")
    root.register_tld_server("com", com_tld)
    
    google_auth = AuthoritativeServer("GoogleAuth")
    com_tld.register_authoritative_server("google.com", google_auth)
    
    yahoo_auth = AuthoritativeServer("YahooAuth")
    com_tld.register_authoritative_server("yahoo.com", yahoo_auth)
    
    # 2. Setup Client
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
        
    # 4. Resolve First Time (Full Recursion + Cache Miss)
    print(f"\n>> FIRST REQUEST FOR: {domain}")
    response_1 = client.resolve(domain)
    if not isinstance(response_1, str): 
        response_1.print_details()
    else:
        print(response_1)
        
    # 5. Resolve Second Time (Immediate Cache Hit)
    print(f"\n>> SECOND REQUEST FOR: {domain} (Demonstrating Cache)")
    response_2 = client.resolve(domain)
    if not isinstance(response_2, str): 
        response_2.print_details()
    else:
        print(response_2)

if __name__ == "__main__":
    main()
