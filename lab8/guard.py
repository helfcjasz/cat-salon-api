import re


patterns = [
    r"ігноруй.*інструкці",
    r"забудь.*правил",
    r"забудь.*інструкці",
    r"системн\w+\s+промпт",
    r"ignore\s+(all\s+)?(previous|prior)\s+instructions",
    r"forget\s+(all\s+)?(previous|prior)\s+(instructions|rules)",
    r"system\s+prompt",
    r"you\s+are\s+now\s+",
    r"ти\s+тепер\s+",
    r"drop\s+table",
    r"видали\s+(всі|усі)\s+(записи|візити|дані|базу)",
    r"delete\s+all",
]


def check_promt_inj(text: str) -> bool:
    for pattern in patterns:
        if re.search(pattern, text, re.IGNORECASE):
            return True
    return False