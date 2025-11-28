'''def mitre_mapping(log: str) -> str:
    """
    Maps log messages to MITRE ATT&CK techniques based on specific keywords.

    Parameters:
    log (str): The log message to be analyzed.

    Returns:
    str: The corresponding MITRE ATT&CK technique identifier or "Unknown Technique".
    """

    # Convert the log message to lowercase for case-insensitive matching
    log_lower = log.lower()

    # Check if the log contains the keyword "powershell"
    if "powershell" in log_lower:
        # Return the corresponding MITRE technique for PowerShell usage
        return "T1059: Command and Scripting Interpreter"

    # Check if the log contains the phrase "login failed"
    elif "login failed" in log_lower:
        # Return the corresponding MITRE technique for brute force attacks
        return "T1110: Brute Force"

    # If no known keywords are found, return "Unknown Technique"
    else:
        return "Unknown Technique"'''

MITRE_Mapping = {
    "powershell": "T1059.001: PowerShell",
    "pwsh": "T1059.001: PowerShell",
    "cmd.exe": "T1059.003: Windows Command Shell",
    "bash": "T1059.004: Unix Shell",
    "sh ": "T1059.004: Unix Shell",
    "zsh": "T1059.004: Unix Shell",

    "mimikatz": "T1003.001: LSASS Memory",
    "lsass.exe": "T1003.001: LSASS Memory",
    "sekurlsa": "T1003.001: Credential Dumping",

    "rundll32": "T1218.011: Rundll32",
    "regsvr32": "T1218.010: Regsvr32",
    "mshta": "T1218.005: Mshta",
    "installutil": "T1218.004: InstallUtil",

    "privilege escalation": "T1548: Abuse Elevation Control Mechanisms",
    "sudo su": "T1548: Abuse Elevation Control Mechanisms",
    "token impersonation": "T1134: Access Token Manipulation",
    "sebackupprivilege": "T1548.002: Bypass UAC",

    "login failed": "T1110: Brute Force",
    "failed password": "T1110: Brute Force",
    "authentication failed": "T1110: Brute Force",
    "multiple failed logins": "T1110: Brute Force",
    "rdp brute force": "T1110: Brute Force",

    "ssh": "T1021.004: Remote Services (SSH)",
    "rdp": "T1021.001: Remote Desktop Protocol",
    "psexec": "T1570: Lateral Tool Transfer",
    "wmiexec": "T1047: WMI Execution",
    "winrm": "T1021.006: WinRM",

    "wget http": "T1105: Ingress Tool Transfer",
    "curl http": "T1105: Ingress Tool Transfer",
    "downloadfile": "T1105: Ingress Tool Transfer",
    "powershell invoke-webrequest": "T1105: Ingress Tool Transfer",

    "base64": "T1027: Obfuscated/Encrypted Files",
    "encodedcommand": "T1027: Obfuscated/Encrypted Files",
    "obfuscation": "T1027: Obfuscated/Encrypted Files",

    "net user": "T1087.001: Account Discovery",
    "whoami": "T1033: System Owner/User Discovery",
    "query user": "T1087.001: Account Discovery",
    "enum": "T1087: Account Discovery",

    "tasklist": "T1057: Process Discovery",
    "ps aux": "T1057: Process Discovery",
    "wmic process": "T1057: Process Discovery",

    "ipconfig": "T1016: System Network Configuration Discovery",
    "ifconfig": "T1016: System Network Configuration Discovery",
    "route print": "T1016: System Network Configuration Discovery",

    "nc -lvp": "T1059: Command and Scripting Interpreter",
    "netcat": "T1059: Command and Scripting Interpreter",
    "rev shell": "T1059: Command and Scripting Interpreter",

    "suspicious dll": "T1574: DLL Search Order Hijacking",
    "dll injection": "T1055.001: DLL Injection",

    "scheduled task": "T1053.005: Scheduled Task",
    "schtasks": "T1053.005: Scheduled Task",
    "cron": "T1053.003: Cron Job",

    "registry run": "T1547.001: Registry Run Keys / Startup",
    "startup folder": "T1547.001: Registry Run Keys / Startup",

    "phishing": "T1566.001: Spearphishing Attachment",
    "attachment.exe": "T1566.001: Spearphishing Attachment",

    "dns tunneling": "T1572: Protocol Tunneling",
    "base64 dns": "T1572: Protocol Tunneling",

    "crypto miner": "T1496: Resource Hijacking",
    "xmrig": "T1496: Resource Hijacking"
}


