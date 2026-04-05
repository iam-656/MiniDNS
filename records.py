from dataclasses import dataclass
from typing import Dict, List

@dataclass
class DNSRecord:
    """Represents a single DNS record (e.g., A, AAAA, NS, CNAME)."""
    name: str
    record_type: str
    ttl: int
    value: str

    def __post_init__(self):
        self.name = self.name.lower()

# Realistic simulation data for DNS records in dictionary format
REALISTIC_DNS_RECORDS = {
    "google.com": {
        "A": [
            "142.250.190.46",
            "142.250.190.78",
            "172.217.164.110"
        ],
        "NS": [
            "ns1.google.com",
            "ns2.google.com",
            "ns3.google.com",
            "ns4.google.com"
        ],
        "MX": [
            "10 smtp.google.com",
            "20 alt1.aspmx.l.google.com",
            "30 alt2.aspmx.l.google.com"
        ]
    },
    "yahoo.com": {
        "A": [
            "74.6.143.25",
            "74.6.143.26",
            "98.137.11.163"
        ],
        "NS": [
            "ns1.yahoo.com",
            "ns2.yahoo.com",
            "ns3.yahoo.com",
            "ns4.yahoo.com",
            "ns5.yahoo.com"
        ],
        "MX": [
            "1 mta5.am0.yahoodns.net",
            "1 mta6.am0.yahoodns.net",
            "1 mta7.am0.yahoodns.net"
        ]
    }
}
