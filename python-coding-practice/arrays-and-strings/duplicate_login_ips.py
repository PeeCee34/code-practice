# Pattern: set lookup for repeats
# Trick: check each IP against the seen set before adding it
# Edge case: an empty list or all-unique IPs returns False


def has_duplicate_ips(ips):
    seen = set()
    for ip in ips:
        if ip in seen:
            return True
        seen.add(ip)
    return False


if __name__ == "__main__":
    print(has_duplicate_ips(["10.0.0.1", "10.0.0.2", "10.0.0.1"]))  # True
    print(has_duplicate_ips(["10.0.0.1", "10.0.0.2", "10.0.0.3"]))  # False
