# MiniDNS Simulation Project

## Overview
This project is an academic simulation of the Domain Name System (DNS). It is completely decoupled from real-networking or socket programming, opting instead for a pure Python Object-Oriented simulation utilizing explicit classes and logic routines. It practically illustrates the distinct phases of resolving a domain, hierarchical iteration (Root -> TLD -> Authoritative), and recursive resolution mechanisms against a cached history database.

## System Specifications
- **Pure Simulation**: Employs Python data structures and functions instead of network socket calls.
- **Architectural Modularity**: Segregated strictly logically into independent servers, caching mechanics, and user clients.
- **Object-Oriented Programming (OOP)**: Server objects are instantiated individually (e.g., `RootServer`, `TLDServer`) and encapsulate state and processing behaviors.
- **Simulated Latency**: Injected manual processing delays (`time.sleep()`) into server processing algorithms explicitly to exhibit latency variations against cached lookups (Miss vs Hit speeds).
- **FIFO Cache Strategy**: First-In First-Out deterministic strategy implemented to demonstrate caching thresholds and basic memory constraint logic.

## Project Structure
- `main.py`: The entry-point script outlining an interactive CLI UI enabling user demonstration and triggering the domain searches.
- `client.py`: The fundamental DNS Stub Resolver interacting conditionally between the local `DNSCache` instance and the top-tier `RootServer`.
- `cache.py`: Maintains a strict `<domain: DNSMessage>` mapping using dictionaries restricted automatically via an overriding FIFO metric.
- `dns_message.py`: Serves as the fundamental messaging packet that ferries variables across every DNS module cleanly without coupling logic processing.
- `records.py`: Instantiates a mock database mapping realistic `A`, `NS`, and `MX` records to string keys (`google.com`, `yahoo.com`).
- `servers/`
  - `root_server.py`: Truncates queries to analyze the TLD suffix and proxies logic to the accompanying `TLDServer`.
  - `tld_server.py`: Distills requested domains from the TLD context and proxies to corresponding specific authoritative boundaries.
  - `authoritative_server.py`: Serves as the authoritative source of truth. Matches full domain searches against the records database mapping string responses over the parsed message format.

## Usage Guide
Run the simulator directly using your standard Python terminal:
```bash
python main.py
```

### CLI Interaction
Upon launching, it requests a domain string. The mock authoritative domain dataset exclusively parses:
- `google.com`
- `yahoo.com`

**First Request**: Submitting a recorded domain prompts a verbose `[CACHE] MISS`, activating iterative resolution traversing every tier of the DNS network. Each tier artificially delays to emulate geographical response times.

**Second Request (Repetition)**: Repeating the exact same domain produces a lightning-fast `[CACHE] HIT`, short-circuiting the network iterations and spitting raw records back instantaneously.

### Terminal Formatter
Logs feature highly expressive symbols providing tracing outputs representing exactly which subsystem (Client, Cache, Network, Root, TLD, Auth) is executing at any specific micro-sequence. The returned layout presents beautifully sectioned lists containing cleanly separated Address, Nameserver, and Mail Exchange identifiers for excellent visual digestion during demonstrations.
