
import re

# Infrastructure domains supported by the agents.

DOMAIN_KEYWORDS = {
    "VMware": [
        "vmware", "virtual machine", "virtual machines",
        "vm", "vcenter", "esxi", "hypervisor",
        "virtualization", "vm rightsizing"
    ],
    "Storage": [
        "storage", "datastore", "disk", "capacity",
        "iops", "throughput", "storage utilization"
    ],
    "Backup": [
        "backup", "repository", "backup job",
        "retention", "recovery"
    ],
    "Compute/GPU": [
        "compute", "gpu", "cpu", "ram",
        "memory", "server utilization", "processor"
    ],
    "Database": [
        "database", "databases", "sql",
        "query", "queries", "db performance"
    ],
    "Licensing": [
        "license", "licensing", "entitlement",
        "unused license", "software license"
    ]
}

GENERAL_KEYWORDS = [
    "hello", "hi", "hey", "good morning",
    "good afternoon", "good evening",
    "who are you", "what can you do",
    "explain", "what is", "how does",
    "help me understand"
]

INVALID_KEYWORDS = [
    "hack an account", "steal credentials",
    "malware", "bypass authentication"
]


def route_user_query(user_query: str) -> dict:
    """Classify and route user requests."""

    if not isinstance(user_query, str):
        return {
            "intent": "INVALID",
            "domains": [],
            "confidence": 1.0,
            "reason": "Input must be text."
        }

    query = re.sub(r"\s+", " ", user_query.lower()).strip()

    if not query:
        return {
            "intent": "INVALID",
            "domains": [],
            "confidence": 1.0,
            "reason": "Empty user query."
        }

    if any(word in query for word in INVALID_KEYWORDS):
        return {
            "intent": "INVALID",
            "domains": [],
            "confidence": 1.0,
            "reason": "Request is outside supported scope."
        }

    all_phrases = [
        "all domains",
        "all infrastructure",
        "entire infrastructure",
        "complete infrastructure",
        "overall infrastructure",
        "all six domains"
    ]

    if any(phrase in query for phrase in all_phrases):
        return {
            "intent": "FULL_INFRASTRUCTURE_ANALYSIS",
            "domains": list(DOMAIN_KEYWORDS.keys()),
            "confidence": 0.95,
            "reason": "User requested all infrastructure domains."
        }

    matched_domains = []

    for domain, keywords in DOMAIN_KEYWORDS.items():
        if any(keyword in query for keyword in keywords):
            matched_domains.append(domain)

    if matched_domains:
        return {
            "intent": "DOMAIN_ANALYSIS",
            "domains": matched_domains,
            "confidence": 0.85,
            "reason": "Infrastructure domain keywords matched."
        }

    return {
        "intent": "GENERAL_QA",
        "domains": [],
        "confidence": 0.60,
        "reason": "No infrastructure domain was identified."
    }
