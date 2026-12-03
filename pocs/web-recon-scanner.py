import sys
import urllib.request
import urllib.error

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "Strict-Transport-Security",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permissions-Policy",
]

def audit_headers(target_url: str) -> None:
    if not target_url.startswith(("http://", "https://")):
        target_url = f"https://{target_url}"

    print(f"[*] Audit des en-têtes de sécurité pour : {target_url}\n")
    try:
        req = urllib.request.Request(
            target_url,
            headers={"User-Agent": "GA-Globale-Innovation-SecAudit/1.0"}
        )
        with urllib.request.urlopen(req, timeout=10) as response:
            headers = dict(response.headers)
            print(f"[+] Statut HTTP : {response.status}\n")

            for header in SECURITY_HEADERS:
                value = headers.get(header)
                if value:
                    print(f"  [OK]      {header}: {value}")
                else:
                    print(f"  [MANQUANT] {header}")

            server = headers.get("Server")
            powered_by = headers.get("X-Powered-By")
            if server or powered_by:
                print("\n[!] Divulgation d'empreinte technique :")
                if server:
                    print(f"  -> Server: {server}")
                if powered_by:
                    print(f"  -> X-Powered-By: {powered_by}")

    except urllib.error.URLError as err:
        print(f"[-] Erreur de connexion : {err.reason}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python web-recon-scanner.py <url>")
        sys.exit(1)
    audit_headers(sys.argv[1])
