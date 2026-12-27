from urllib.parse import urlparse

SUSPICIOUS = ["login", "verify", "secure", "account", "update", "banking"]

def analyze_url(url):
    if not url.lower().startswith(("http://", "https://")):
        url = "http://" + url
    parsed = urlparse(url)
    host = parsed.hostname or ""
    reasons = []
    if len(url) > 75:
        reasons.append("long URL")
    if "@" in url:
        reasons.append("@ symbol")
    if host.replace(".", "").isdigit():
        reasons.append("raw IP address")
    if host.count(".") > 3:
        reasons.append("too many subdomains")
    if any(w in url.lower() for w in SUSPICIOUS):
        reasons.append("suspicious keyword")
    return len(reasons), reasons

def main():
    url = input("Enter a URL: ").strip()
    if not url:
        print("No URL entered.")
        return
    score, reasons = analyze_url(url)
    print(f"Risk score: {score} out of 5")
    for r in reasons:
        print(f"- {r}")
    verdict = "Suspicious" if score >= 3 else "No obvious red flags (not a guarantee)"
    print(f"Verdict: {verdict}")
if __name__ == "__main__":
    main()
